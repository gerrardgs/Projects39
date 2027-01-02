"""Search the Projects 39 practice catalog offline, without evaluating JavaScript."""

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LIBRARY = ROOT / ".agents/skills/hardskills-accelerated-learning/assets/practice"
PREFIX = "const practiceData = "
REVIEWS = LIBRARY / "sources.js"


def read_data(path, prefix):
    text = path.read_text(encoding="utf8").strip()
    if not (text.startswith(prefix) and text.endswith(";")):
        raise ValueError("Unexpected practice data wrapper")
    return json.loads(text[len(prefix) : -1])


def load_catalog(path=LIBRARY / "catalog.js"):
    return read_data(path, PREFIX)


def load_reviews():
    return read_data(REVIEWS, "const sourceReviews = ")


def search(data, query="", *, source=None, group=None, status=None):
    words = query.casefold().split()
    for item in data["items"]:
        if source and source != item["source"]:
            continue
        if group and group not in item["groups"]:
            continue
        if status and status != item["status"]:
            continue
        route = data["routes"][item["route"]]
        fields = [
            item["name"],
            item.get("note", ""),
            item["source"],
            *item["groups"],
            route["title"],
            route["skill"].replace("-", " "),
            item["url"],
        ]
        haystack = " ".join(fields).casefold()
        if all(word in haystack for word in words):
            yield item


def research_notes(rows, query="", allow_fallback=False):
    keys = {row["route"] for row in rows}
    words = query.casefold().split()
    for note in load_reviews():
        if keys.intersection(note["routes"]):
            yield note
        elif not rows and allow_fallback and words:
            text = " ".join(
                [note["title"], note["finding"], *[s["label"] for s in note["links"]]]
            )
            if all(word in text.casefold() for word in words):
                yield note


def print_brief(data, rows, notes, query):
    print(f"# Research brief · {query or 'Practice library'}")
    print(
        f"\nOffline snapshot dated {data['date']}. Recheck live sources for the task."
    )
    if rows:
        print(f"\n## Starting points · showing {min(5, len(rows))} of {len(rows)}")
        for row in rows[:5]:
            route = data["routes"][row["route"]]
            print(
                f"- {row['name']} · {row['status']} · {row['url'] or 'local exercise only'}"
            )
            print(
                f"  .agents/skills/{route['skill']}/SKILL.md · Project {route['project']} / Case {route['case']:02}"
            )
    else:
        print("\nNo catalog entry matched. Start with the closest domain skill.")
    for note in notes:
        print(f"\n## {note['title']} · checked {note['checked']}")
        print(note["finding"])
        for source in note["links"]:
            print(f"- {source['label']} — {source['url']}")
        print(f"Try next — {note['idea']}")
        print(f"Recheck — {note['trigger']}")
    print(
        """
## Check before applying
1. State the decision, version, audience, location and relevant period.
2. Read the current primary source. Record the passage, effective date and date checked.
3. Find a new independent source or counterexample. Explain any disagreement.
4. Separate supported facts from inspiration. Test one adaptation against a baseline.
5. Record the outcome, remaining uncertainty and what should trigger another check.
""".rstrip()
    )


def main(argv=None):
    data = load_catalog()
    items = data["items"]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "query", nargs="?", default="", help="all search words must match"
    )
    for key in ("source", "status"):
        parser.add_argument("--" + key, choices=sorted({item[key] for item in items}))
    parser.add_argument(
        "--group", choices=sorted({g for i in items for g in i["groups"]})
    )
    output = parser.add_mutually_exclusive_group()
    output.add_argument(
        "--details", action="store_true", help="include exercises and checks"
    )
    output.add_argument(
        "--json", action="store_true", help="emit matched records and routes"
    )
    output.add_argument(
        "--brief",
        action="store_true",
        help="assemble a dated research brief for a topic",
    )
    args = parser.parse_args(argv)
    rows = list(
        search(
            data, args.query, source=args.source, group=args.group, status=args.status
        )
    )
    if args.brief or args.json:
        notes = research_notes(
            rows,
            args.query,
            allow_fallback=not (args.source or args.status or args.group),
        )
    if args.brief:
        print_brief(data, rows, notes, args.query)
        return
    if args.json:
        routes = {row["route"]: data["routes"][row["route"]] for row in rows}
        print(
            json.dumps(
                {
                    "date": data["date"],
                    "items": rows,
                    "routes": routes,
                    "reviews": list(notes),
                },
                ensure_ascii=False,
                indent=2,
            )
        )
        return
    print(f"{len(rows)} of {len(items)} resources · {data['date']}")
    for row in rows:
        route = data["routes"][row["route"]]
        print(
            f"{row['name']} · {row['source']} · {' / '.join(row['groups'])} · {row['status']}"
        )
        if row.get("note"):
            print(f"  {row['note']}")
        if row["url"]:
            print(f"  {row['url']}")
        if args.details:
            print(
                f"  {route['title']} · Project {route['project']} / Case {route['case']:02}"
            )
            print(f"  .agents/skills/{route['skill']}/SKILL.md")
            print(f"  Try it — {route['exercise']}")
            print(f"  Check — {route['check']}\n")


if __name__ == "__main__":
    main()
