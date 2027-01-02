"""Run with python -m unittest discover -s scripts. All edits use temporary copies."""

import unittest
from collections import Counter
from pathlib import Path
from tempfile import TemporaryDirectory

from check_examples import document_examples
from check_project import (
    MD,
    ROOT,
    anchors,
    check_links,
    destinations,
    frontmatter,
    local_target,
    metadata,
    prompt_labels,
    syntax_checks,
)


class MarkdownChecks(unittest.TestCase):
    def test_links_inside_code_are_ignored(self):
        text = "`[sample](missing)`\n\n```text\n[sample](missing)\n```\n\n[real](README.md)"
        self.assertEqual(list(destinations(MD.parse(text))), [(7, "README.md")])

    def test_repeated_heading_with_formatting(self):
        headings = anchors(
            MD.parse("## 3. Run the **checks**\n\n## 3. Run the `checks`")
        )
        self.assertEqual(headings, {"3-run-the-checks", "3-run-the-checks-1"})

    def test_fence_table_and_json(self):
        for text, message in [
            ("```text\nunfinished", "unterminated"),
            ("```json\n{bad}\n```", "invalid JSON"),
            ("| a | b |\n| --- | --- |\n| a |", "column count"),
        ]:
            with self.subTest(message=message):
                self.assertIn(message, " ".join(syntax_checks(MD.parse(text), text)))
        good = "| a | b |\n| --- | --- |\n| a\\|x | y |"
        self.assertEqual(syntax_checks(MD.parse(good), good), [])

    def test_prompt_must_have_one_nonempty_example(self):
        block = "```text\nSample\n```\n"
        for count in (0, 1, 2):
            with self.subTest(count=count):
                errors: list[str] = []
                text = "### 1.1 One\n" + block * count + "### 1.2 Two\n" + block
                self.assertEqual(prompt_labels(text, errors), ["1.1", "1.2"])
                self.assertEqual(len(errors), int(count != 1))

    def test_relative_link_boundaries_and_case(self):
        source = Path("guide.md")
        with TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            (root / "Guide A.md").touch()
            self.assertEqual(
                local_target(root, source, "Guide%20A.md#run"),
                (Path("Guide A.md"), "run"),
            )
            for href in (
                "guide%20a.md",
                "missing.md",
                "..",
                "%2e%2e",
                "/tmp",
                "http://example.com",
                "//example.com",
                "file:///tmp",
            ):
                with self.subTest(href=href), self.assertRaises(ValueError):
                    local_target(root, source, href)

    def test_link_in_prose_is_not_a_second_catalog_row(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            source = Path("guide.md")
            (root / source).touch()
            docs = {
                source: MD.parse(
                    "# Start\n\n[link](#missing)\n\n| Title |\n| --- |\n| [link](#start) |"
                )
            }
            errors: list[str] = []
            links, rows = check_links(root, docs, Counter(), errors)
            self.assertEqual(links[source], [source, source])
            self.assertEqual(rows[source], [source])
            self.assertEqual(len(errors), 1)
            self.assertIn("unknown heading", errors[0])


class MetadataChecks(unittest.TestCase):
    def test_duplicate_yaml(self):
        with self.assertRaisesRegex(ValueError, "duplicate"):
            frontmatter("---\ndescription: A\ndescription: B\n---\n")

    def test_non_mapping_yaml(self):
        with self.assertRaisesRegex(TypeError, "mapping"):
            frontmatter("---\n- missing keys\n---\n")

    def test_wrong_skill_name(self):
        with self.assertRaisesRegex(ValueError, "parent folder"):
            metadata(
                Path("task/SKILL.md"), '---\nname: other\ndescription: "Short"\n---\n'
            )

    def test_rule_trigger(self):
        text = '---\ntrigger: always_on\ndescription: "Short"\n---\n'
        metadata(Path("05-rule.md"), text)
        with self.assertRaisesRegex(ValueError, "model_decision"):
            metadata(Path("06-rule.md"), text)


class ExampleChecks(unittest.TestCase):
    def test_inconsistent_examples(self):
        changes = [
            ("README.md", "gives 5 months", "gives 6 months", "payback"),
            ("docs/GLOBAL-CERT*.md", "USD 1,600–2,000", "USD 1,500–2,000", "FRM"),
            (
                ".agents/skills/*/references/loudness*.md",
                "-0.68 dBTP",
                "-0.08 dBTP",
                "Audio",
            ),
            (
                ".agents/skills/*/references/prepress*.md",
                "3.175 mm",
                "3.157 mm",
                "Print",
            ),
            ("docs/ROADMAP*.md", "4³ = 64", "4³ = 63", "Case 04"),
            (
                "docs/ROADMAP*.md",
                "at most `10` connections",
                "at most `11` connections",
                "Connection budget",
            ),
            ("docs/RECRUITMENT*.md", "40% = 0.75", "40% = 0.85", "Selection rates"),
        ]
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            examples = []
            for pattern, before, after, message in changes:
                (source,) = ROOT.glob(pattern)
                path = root / source.relative_to(ROOT)
                path.parent.mkdir(parents=True, exist_ok=True)
                data = source.read_text(encoding="utf8")
                self.assertIn(before, data)
                path.write_text(data, encoding="utf8")
                examples.append((path, data, before, after, message))
            document_examples(root)
            for path, data, before, after, message in examples:
                with self.subTest(document=path.name, check=message):
                    try:
                        path.write_text(data.replace(before, after), encoding="utf8")
                        with self.assertRaisesRegex(ValueError, message):
                            document_examples(root)
                    finally:
                        path.write_text(data, encoding="utf8")
