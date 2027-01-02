"""Offline tests for the resource snapshot, routing and worked examples."""

import io
import json
import re
import sqlite3
import unittest
from collections import Counter
from contextlib import closing, redirect_stdout
from datetime import date
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import urlsplit

import practice


class PracticeLibrary(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = practice.load_catalog()
        cls.items = cls.data["items"]
        cls.routes = cls.data["routes"]

    def test_sources_and_categories(self):
        date.fromisoformat(self.data["date"])
        self.assertEqual(
            Counter(row["source"] for row in self.items),
            {
                "Shared tables": 201,
                "Shared references": 12,
                "roadmap.sh": 131,
                "Projects 39": 46,
                "Social recommendations": 7,
            },
        )
        shared = list(practice.search(self.data, source="Shared tables"))
        self.assertEqual(len({i["name"] for i in shared}), len(shared))
        categories = Counter(g for i in shared for g in i["groups"])
        self.assertEqual(len(categories), 18)
        self.assertEqual(sum(categories.values()), 211)
        self.assertEqual(sum(len(i["groups"]) == 2 for i in shared), 10)
        roadmaps = list(practice.search(self.data, source="roadmap.sh"))
        self.assertEqual(
            Counter(g for i in roadmaps for g in i["groups"]),
            {
                "Role": 31,
                "Skill": 62,
                "Best practice": 5,
                "Directories and study resources": 33,
            },
        )
        for row in roadmaps:
            self.assertEqual(urlsplit(row["url"]).hostname, "roadmap.sh")

    def test_evidence_and_unique_destinations(self):
        self.assertEqual(
            Counter(i["status"] for i in self.items),
            {
                "Listed": 131,
                "Updated": 13,
                "Page found": 203,
                "Unconfirmed": 19,
                "Name only": 12,
                "Local": 19,
            },
        )
        seen = set()
        for row in self.items:
            with self.subTest(name=row["name"]):
                self.assertTrue(row["name"].strip())
                self.assertTrue(row["groups"])
                self.assertEqual(len(set(row["groups"])), len(row["groups"]))
                if row["status"] in {"Name only", "Local"}:
                    self.assertEqual(row["url"], "")
                    continue
                url = urlsplit(row["url"])
                self.assertEqual(url.scheme, "https")
                self.assertTrue(url.hostname)
                self.assertFalse(url.username or url.password or url.fragment)
                self.assertNotIn(
                    url.hostname, {"chatgpt.com", "labs.play-with-docker.com"}
                )
                if url.hostname == "www.youtube.com" and url.path == "/watch":
                    self.assertRegex(url.query, r"^v=[A-Za-z0-9_-]{11}$")
                else:
                    self.assertFalse(url.query)
                key = (url.hostname, url.path.rstrip("/"), url.query)
                self.assertNotIn(key, seen)
                seen.add(key)

    def test_social_tutorials_and_review_prompts(self):
        lessons = list(practice.search(self.data, group="Automation tutorials"))
        self.assertEqual(
            [item["url"].split("?v=")[-1] for item in lessons],
            ["7_PeuTsx7UM", "3L48KfOrIo8", "s4hF6VbyOQU", "avQMU1yJkyY", "K1VwNCfBYE8"],
        )
        repositories = list(practice.search(self.data, group="Repository leads"))
        self.assertEqual(
            {r["url"] for r in repositories},
            {
                "https://github.com/erkamyaman/rust-anything",
                "https://github.com/msitarzewski/agency-agents",
            },
        )
        manual = (practice.ROOT / "docs/PROMPT-LIBRARY.md").read_text(encoding="utf8")
        prompts = list(practice.search(self.data, group="Prompt practice"))
        self.assertEqual(len(prompts), 10)
        for number, item in enumerate(prompts, 1):
            route = self.routes[item["route"]]
            header = f"13.{number} {route['title']}"
            body = manual.split("### " + header + "\n```text\n", 1)[1]
            text, tail = body.split("\n```", 1)
            self.assertEqual(" ".join(text.split()), route["exercise"])
            self.assertTrue(tail.startswith("\n\n**Check** — " + route["check"]))
        self.assertEqual(
            next(practice.search(self.data, "uji asumsi"))["route"], "prompt1"
        )

    def test_exercises_resolve_to_skills_projects_and_cases(self):
        skills = practice.ROOT / ".agents/skills"
        casebook = (
            practice.ROOT / "docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md"
        ).read_text(encoding="utf8")
        projects = set(
            map(int, re.findall(r"^(\d+)\. [🟢🟡🔴]", casebook, re.MULTILINE))
        )
        cases = set(map(int, re.findall(r"^### Case (\d+) ", casebook, re.MULTILINE)))
        self.assertEqual(len(self.routes), 62)
        self.assertEqual(set(self.routes), {i["route"] for i in self.items})
        self.assertEqual(
            {r["skill"] for r in self.routes.values()},
            {p.parent.name for p in skills.glob("*/SKILL.md")},
        )
        for key, route in self.routes.items():
            with self.subTest(route=key):
                self.assertIn(route["project"], projects)
                self.assertIn(route["case"], cases)
                for field in ("title", "exercise", "check"):
                    self.assertTrue(route[field].strip())

    def test_source_coverage_and_dates(self):
        notes = practice.load_reviews()
        self.assertEqual(len(notes), 25)
        self.assertEqual(
            {key for note in notes for key in note["routes"]}, set(self.routes)
        )
        self.assertEqual(len({note["title"] for note in notes}), len(notes))
        urls = set()
        for note in notes:
            with self.subTest(title=note["title"]):
                date.fromisoformat(note["checked"])
                self.assertTrue(note["links"])
                for key in ("finding", "idea", "trigger"):
                    self.assertTrue(note[key].strip())
                for link in note["links"]:
                    self.assertTrue(link["label"].strip())
                    url = urlsplit(link["url"])
                    self.assertEqual(url.scheme, "https")
                    self.assertTrue(url.hostname)
                    self.assertFalse(
                        url.username or url.password or "utm_" in url.query
                    )
                    urls.add(link["url"])
        self.assertEqual(len(urls), 55)

    def test_technical_and_non_technical_briefs(self):
        for query, expected, excluded in (
            ("YouTube reach", "engaged views", "Docker lab retirement"),
            ("Play with Docker", "1 March 2026", "YouTube"),
            ("Pontianak", "BPS Kota Pontianak", "PostgreSQL"),
            ("no such resource zzz", "No catalog entry matched", "https://"),
        ):
            with self.subTest(query=query):
                output = io.StringIO()
                with redirect_stdout(output):
                    practice.main([query, "--brief"])
                result = output.getvalue()
                self.assertIn("Offline snapshot", result)
                self.assertIn(expected, result)
                self.assertNotIn(excluded, result)

    def test_browser_assets_and_relative_links(self):
        page = (practice.LIBRARY / "index.html").read_text(encoding="utf8")
        targets = re.findall(r'(?:src|href)="([^"]+)"', page)
        for target in targets:
            if not target.startswith("#"):
                path = (practice.LIBRARY / target).resolve()
                self.assertTrue(
                    path.is_relative_to(practice.ROOT) and path.is_file(), target
                )
        self.assertEqual(
            re.findall(r'<script defer src="([^"]+)"', page),
            ["catalog.js", "sources.js", "library.js"],
        )

    def test_filter_intersection_and_aliases(self):
        def names(query, **filters):
            return [i["name"] for i in practice.search(self.data, query, **filters)]

        self.assertEqual(names("sql", source="roadmap.sh", group="Skill"), ["SQL"])
        self.assertEqual(
            names("SadServers", group="Hands-on simulations"), ["SadServers"]
        )
        self.assertEqual(names("SadServers", group="Cloud and DevOps"), ["SadServers"])
        self.assertEqual(
            names("google skills", status="Updated"), ["Google Cloud Skills Boost"]
        )
        self.assertEqual(names("retired docker"), ["Play with Docker"])
        self.assertEqual(names("youtube", source="roadmap.sh"), [])

    def test_json_exports_only_matching_routes(self):
        output = io.StringIO()
        with redirect_stdout(output):
            practice.main(["TLX", "--json"])
        result = json.loads(output.getvalue())
        self.assertEqual(list(result["routes"]), ["algo"])
        self.assertEqual(len(result["items"]), 2)

    def test_note_only_matches_are_searchable(self):
        output = io.StringIO()
        with redirect_stdout(output):
            practice.main(["Pontianak", "--json"])
        result = json.loads(output.getvalue())
        self.assertEqual(result["items"], [])
        self.assertEqual(
            [r["title"] for r in result["reviews"]], ["Local data in Indonesia"]
        )

    def test_unexpected_script_rejected(self):
        with TemporaryDirectory() as temp:
            path = Path(temp) / "catalog.js"
            path.write_text(
                "const practiceData = {}; alert('extra code');", encoding="utf8"
            )
            with self.assertRaises(ValueError):
                practice.load_catalog(path)

    def test_join_example(self):
        with closing(sqlite3.connect(":memory:")) as db:
            db.executescript("""
                CREATE TABLE orders(id INTEGER PRIMARY KEY, amount INTEGER);
                CREATE TABLE tags(order_id INTEGER, tag TEXT);
                INSERT INTO orders VALUES (1, 12), (2, 5);
                INSERT INTO tags VALUES (1, 'large'), (1, 'red');
            """)
            query = """SELECT COUNT(*), SUM(amount), SUM(DISTINCT amount)
                       FROM orders LEFT JOIN tags ON orders.id = tags.order_id"""
            self.assertEqual(db.execute(query).fetchone(), (3, 29, 17))
            self.assertEqual(
                db.execute("SELECT SUM(amount) FROM orders").fetchone()[0], 17
            )
            db.execute("INSERT INTO orders VALUES (3, 12)")
            self.assertEqual(db.execute(query).fetchone(), (4, 41, 17))
            self.assertEqual(
                db.execute("SELECT SUM(amount) FROM orders").fetchone()[0], 29
            )
