"""Offline consistency checks for the December 2026 snapshot. Never load a candidate."""

import csv
import unittest
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

SKILLS = Path(__file__).resolve().parents[1] / ".agents" / "skills"
REGISTER = (
    SKILLS
    / "agent-harness-setup-guardrails-and-subagents"
    / "assets"
    / "social-skill-leads.csv"
)
POSTS = {"A": ("Dhak9vBgMx6", 6, 8), "B": ("DhiByeZk0QB", 5, 6)}


class SocialSkillIntake(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with REGISTER.open(encoding="utf-8", newline="") as stream:
            cls.cards = list(csv.DictReader(stream, strict=True))

    def test_one_record_per_slide_position(self):
        expected = {
            f"{post}{slide}.{slot}": f"https://www.instagram.com/p/{code}/?img_index={slide}"
            for post, (code, slides, width) in POSTS.items()
            for slide in range(2, slides + 2)
            for slot in range(1, width + 1)
        }
        self.assertCountEqual([row["card"] for row in self.cards], list(expected))
        for row in self.cards:
            self.assertEqual(row["slide_url"], expected[row["card"]])

    def test_snapshot_is_inert_and_complete(self):
        for row in self.cards:
            with self.subTest(card=row["card"]):
                self.assertNotIn(None, row)
                for value in row.values():
                    self.assertTrue(value and value.strip())
                    self.assertNotIn(value.lstrip()[0], "=+-@")
                self.assertEqual(row["status"], "Unverified")
                self.assertEqual(row["sandbox_runtime"], "Not run")
                if row["card"].startswith("B"):
                    self.assertIn(row["identity"], {"Candidate only", "Ambiguous"})
                    self.assertEqual(row["printed_repo"], "Name only")
                else:
                    self.assertEqual(row["stars_as_printed"], "Not shown")

    def test_owner_and_file_evidence(self):
        repositories = set()
        for row in self.cards:
            with self.subTest(card=row["card"]):
                source = urlsplit(row["upstream_or_candidate"])
                evidence = urlsplit(row["evidence_file"])
                for url in (source, evidence):
                    self.assertEqual((url.scheme, url.netloc), ("https", "github.com"))
                    self.assertNotIn("..", url.path.split("/"))
                repo = source.path.split("/")[1:3]
                self.assertEqual(repo[0], row["github_owner"])
                self.assertEqual(evidence.path.split("/")[1:4], [*repo, "blob"])
                if row["identity"] in {"Repository named", "Archived"}:
                    self.assertEqual("/".join(repo), row["printed_repo"])
                self.assertRegex(row["git_blob_sha1"], r"^[0-9a-f]{40}$")
                self.assertLessEqual(
                    date.fromisoformat(row["last_push_utc"]), date(2026, 12, 31)
                )
                repositories.add(tuple(repo))
        self.assertEqual(len(repositories), 50)

    def test_routes_resolve_to_local_skills(self):
        routes = {row["local_skill"] for row in self.cards}
        self.assertEqual(len(routes), 16)
        for route in routes:
            self.assertRegex(route, r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
            self.assertTrue((SKILLS / route / "SKILL.md").is_file(), route)
