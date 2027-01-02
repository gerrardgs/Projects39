"""Check the Projects 39 Markdown collection offline. Never run snippets from documents."""

from __future__ import annotations

import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import unquote, urlsplit

try:
    import yaml
    from markdown_it import MarkdownIt
except ModuleNotFoundError as exc:
    sys.exit(
        f"Missing {exc.name}. Install scripts/requirements.txt in the active environment."
    )

ROOT = Path(__file__).resolve().parents[1]
MD = MarkdownIt().enable("table")
SKILLS = Path(".agents/skills")
RULES = Path(".agents/rules")
REQUIRED = {
    "rules": 20,
    "skills": 36,
    "annexes": 13,
    "guides": 9,
    "scenarios": 107,
    "prompts": 88,
    "interview questions": 64,
    "practice projects": 64,
    "cases": 40,
    "manuals including index": 19,
}


def frontmatter(text: str) -> dict:
    if not text.startswith("---\n"):
        raise ValueError("expected YAML header on line 1")
    header, sep, _ = text[4:].partition("\n---\n")
    if not sep:
        raise ValueError("missing YAML closing delimiter")
    data = yaml.safe_load(header)
    if not isinstance(data, dict):
        raise TypeError("expected a YAML mapping")
    fields = yaml.compose(header, Loader=yaml.SafeLoader).value
    keys = [key.value for key, _ in fields]
    if not all(isinstance(key, str) for key in keys):
        raise TypeError("expected text keys in YAML header")
    if len(keys) != len(set(keys)):
        raise ValueError("duplicate YAML key")
    desc = data.get("description")
    if not isinstance(desc, str) or not desc.strip():
        raise ValueError("missing description")
    return data


def metadata(path: Path, text: str) -> None:
    data = frontmatter(text)
    if path.name == "SKILL.md":
        name = path.parent.name
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64:
            raise ValueError("invalid skill folder name")
        if data.get("name") != name:
            raise ValueError("skill name must match its parent folder")
        if len(data["description"]) > 1024 or len(text.splitlines()) >= 500:
            raise ValueError("skill exceeds the local description or length limit")
    else:
        if not re.fullmatch(r"\d{2}-[a-z0-9-]+\.md", path.name):
            raise ValueError("invalid rule filename")
        trigger = "always_on" if int(path.name[:2]) <= 5 else "model_decision"
        if data.get("trigger") != trigger:
            raise ValueError(f"expected trigger {trigger}")
        if len(text) > 12000 or not re.search(r'^description: "', text, re.MULTILINE):
            raise ValueError("check rule length and quoted description")


def destinations(tokens):
    for token in tokens:
        for child in token.children or []:
            if child.type in {"link_open", "image"}:
                yield (
                    token.map[0] + 1,
                    child.attrGet("href") or child.attrGet("src") or "",
                )


def anchors(tokens) -> set[str]:
    # GitHub-style slugs for this project's headings, including repeated headings.
    result: set[str] = set()
    for i, token in enumerate(tokens):
        if token.type != "heading_open":
            continue
        title = "".join(
            t.content
            for t in tokens[i + 1].children or []
            if t.type in {"text", "code_inline"}
        )
        base = re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-")
        slug = base
        index = 1
        while slug in result:
            slug = f"{base}-{index}"
            index += 1
        result.add(slug)
    return result


def local_target(root: Path, source: Path, href: str) -> tuple[Path, str] | None:
    uri = urlsplit(href)
    if uri.scheme == "https" and uri.hostname:
        return None
    if (
        not href
        or uri.scheme
        or uri.netloc
        or unquote(uri.path).startswith("/")
        or "\\" in unquote(uri.path)
    ):
        raise ValueError("expected an HTTPS URL or relative project link")
    path = source.parent / unquote(uri.path) if uri.path else source
    target = (root / path).resolve()
    if not target.is_relative_to(root) or not target.exists():
        raise ValueError(f"missing or out-of-project target {href}")
    relative = target.relative_to(root)
    current = root
    for part in relative.parts:
        if not any(f.name == part for f in current.iterdir()):
            raise ValueError(f"incorrect target capitalization {href}")
        current /= part
    return relative, unquote(uri.fragment)


def syntax_checks(tokens, text: str) -> list[str]:
    errors: list[str] = []
    lines = text.splitlines()
    for token in tokens:
        if token.type not in {"fence", "table_open"}:
            continue
        start, end = token.map
        if token.type == "table_open":
            widths = [
                len(re.split(r"(?<!\\)\|", line.strip().strip("|")))
                for line in lines[start:end]
            ]
            errors.extend(
                f"{start + i + 1}: table column count differs from header"
                for i, n in enumerate(widths)
                if n != widths[0]
            )
        elif end <= start + 1 or not re.fullmatch(
            re.escape(token.markup[0]) + "{" + str(len(token.markup)) + ",}",
            lines[end - 1].strip(),
        ):
            errors.append(f"{start + 1}: unterminated code fence")
        elif token.info.strip() == "json":
            try:
                json.loads(token.content)
            except ValueError as exc:
                errors.append(f"{start + 1}: invalid JSON example ({exc})")
    return errors


def prompt_labels(content: str, errors: list[str]) -> list[str]:
    labels = []
    active = ""
    blocks = 0
    tokens = MD.parse(content)
    for i, t in enumerate(tokens):
        if t.type == "heading_open" and t.tag in {"h2", "h3"}:
            if active and blocks != 1:
                errors.append(
                    f"prompt {active}: expected one non-empty text block, got {blocks}"
                )
            active = ""
            blocks = 0
            if t.tag == "h3":
                match = re.match(r"(\d+\.\d+)\b", tokens[i + 1].content)
                if match:
                    active = match[1]
                    labels.append(active)
                else:
                    errors.append(f"missing prompt number at {tokens[i + 1].content}")
        elif t.type == "fence" and t.info.strip() == "text" and t.content.strip():
            if not active:
                errors.append("text block without a numbered prompt")
            blocks += 1
    if active and blocks != 1:
        errors.append(
            f"prompt {active}: expected one non-empty text block, got {blocks}"
        )
    return labels


def check_inventory(files: dict[Path, str], counts: Counter, errors: list[str]) -> None:
    casebook = files[Path("docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md")]
    interview = files[
        Path("docs/RECRUITMENT-INTERVIEW-PSYCHOTEST-AND-CASE-PLAYBOOK.md")
    ]
    for label, content, pattern in [
        ("interview questions", interview, r"^\| \*\*Q(\d+)\*\*"),
        ("practice projects", casebook, r"^(\d+)\. [🟢🟡🔴]"),
        ("cases", casebook, r"^### Case (\d+) "),
    ]:
        items = list(map(int, re.findall(pattern, content, re.MULTILINE)))
        counts[label] = len(items)
        if items != list(range(1, len(items) + 1)):
            errors.append(f"{label} must be numbered consecutively from 1")
    scenarios = files[Path("docs/DOMAIN-AND-LIFE-COVERAGE.md")]
    counts["scenarios"] = sum(
        s.startswith("| ") and "](" in s for s in scenarios.splitlines()
    )
    prompts = files[Path("docs/PROMPT-LIBRARY.md")]
    labels = prompt_labels(prompts, errors)
    counts["prompts"] = len(labels)
    if len(set(labels)) != len(labels):
        errors.append("duplicate prompt number")
    compat = files[Path("docs/ALL-PUBLIC-AI-TOOLS-COMPATIBILITY.md")]
    _, separator, section = compat.partition("## 3. Copy-paste prompts")
    if not separator:
        errors.append("missing copy-paste prompt section")
    sizes = [
        len(t.content.rstrip("\n")) if t.content.strip() else 0
        for t in MD.parse(section)
        if t.type == "fence" and t.info == "text"
    ]
    if len(sizes) != 2 or not 0 < sizes[0] < 1500 or not 0 < sizes[1] < 4000:
        errors.append(
            f"expected two prompts below 1500 and 4000 characters, got {sizes}"
        )
    for name, expected in REQUIRED.items():
        if counts[name] != expected:
            errors.append(
                f"{name}: expected {expected}, found {counts[name]}. Reconcile the catalog and release counts."
            )


def check_catalog(files, links, table_links, counts, errors):
    rules = sorted(p for p in files if p.parent == RULES)
    skills = sorted(
        p for p in files if p.parent.parent == SKILLS and p.name == "SKILL.md"
    )
    annexes = [
        p for p in files if p.parent.name == "references" and SKILLS in p.parents
    ]
    counts.update(rules=len(rules), skills=len(skills), annexes=len(annexes))
    if [p.name[:2] for p in rules] != [f"{i:02d}" for i in range(1, len(rules) + 1)]:
        errors.append("rule numbers are missing, duplicated or unordered")
    for path in rules + skills:
        try:
            metadata(path, files[path])
        except (ValueError, TypeError, yaml.YAMLError) as exc:
            errors.append(f"{path}: {exc}")
    for source, targets in [
        (Path("AGENTS.md"), rules),
        (Path(".agents/SKILLS.md"), skills),
    ]:
        # Links in surrounding prose may repeat the catalog entries.
        rows = Counter(table_links[source])
        for path in targets:
            if rows[path] != 1:
                errors.append(f"{source}: expected one catalog link for {path}")
    for entry in rules + skills + annexes:
        if entry not in links[Path("README.md")]:
            errors.append(f"README.md: missing {entry}")
    for annex in annexes:
        parent = annex.parents[1] / "SKILL.md"
        if annex not in links[parent]:
            errors.append(f"{parent}: missing reference to {annex}")
    core = files[Path("AGENTS.md")]
    if len(core.splitlines()) >= 200:
        errors.append("AGENTS.md exceeds the local length target")
    for skill in skills:
        if f"`{skill.parent.name}`" not in core:
            errors.append(f"AGENTS.md: missing {skill.parent.name}")
    counts["core bytes"] = sum(
        len(files[p].encode()) for p in [Path("AGENTS.md"), *rules[:5]]
    )
    counts["manuals including index"] = sum(p.parent == Path("docs") for p in files)
    counts["guides"] = sum(p.parent == Path("ANTIGRAVITY") for p in files)


def check_adapters(root, files):
    gemini = json.loads((root / ".gemini/settings.json").read_text(encoding="utf8"))
    aider = yaml.safe_load((root / ".aider.conf.yml").read_text(encoding="utf8"))
    if gemini["context"]["fileName"] != ["AGENTS.md", "GEMINI.md"] or aider["read"] != [
        "AGENTS.md"
    ]:
        raise ValueError("check Gemini and Aider context files")
    imports = re.findall(r"^@(.+)$", files[Path("CLAUDE.md")], re.MULTILINE)
    expected = ["AGENTS.md"] + sorted(str(p) for p in files if p.parent == RULES)[:5]
    if imports != expected:
        raise ValueError("CLAUDE.md must import the core and rules 01–05")


def check_links(root, docs, counts, errors):
    links = defaultdict(list)
    table_links = defaultdict(list)
    headings = {p: anchors(ts) for p, ts in docs.items()}
    for path, tokens in docs.items():
        table_lines = {
            line
            for t in tokens
            if t.type == "table_open"
            for line in range(t.map[0] + 1, t.map[1] + 1)
        }
        for line, href in destinations(tokens):
            try:
                target = local_target(root, path, href)
            except (ValueError, OSError, RuntimeError) as exc:
                errors.append(f"{path}:{line}: {exc}")
                continue
            if target is None:
                counts["HTTPS references"] += 1
                continue
            dest, fragment = target
            counts["local links"] += 1
            links[path].append(dest)
            if line in table_lines:
                table_links[path].append(dest)
            if fragment and fragment not in headings.get(dest, set()):
                errors.append(f"{path}:{line}: unknown heading {href}")
    return links, table_links


def audit(root: Path) -> tuple[Counter, list[str]]:
    root = root.resolve()
    files = {
        p.relative_to(root): p.read_text(encoding="utf8")
        for p in root.glob("*.md")
        if not p.is_symlink()
    }
    for folder in (".agents", ".github", "docs", "ANTIGRAVITY"):
        for path in sorted((root / folder).rglob("*.md")):
            if path.is_symlink() or not path.resolve().is_relative_to(root):
                raise ValueError(f"outside the document tree: {path.name}")
            files[path.relative_to(root)] = path.read_text(encoding="utf8")
    errors: list[str] = []
    counts = Counter({"Markdown files": len(files)})
    docs = {p: MD.parse(s) for p, s in files.items()}
    for path, tokens in docs.items():
        errors.extend(f"{path}:{msg}" for msg in syntax_checks(tokens, files[path]))
    links, table_links = check_links(root, docs, counts, errors)
    check_catalog(files, links, table_links, counts, errors)
    check_inventory(files, counts, errors)
    check_adapters(root, files)
    return counts, errors


if __name__ == "__main__":
    try:
        counts, errors = audit(ROOT)
    except (OSError, ValueError, KeyError, TypeError, yaml.YAMLError) as failure:
        sys.exit(f"Project verification failed: {failure}")
    print(", ".join(f"{n} {label}" for label, n in counts.items()))
    if errors:
        sys.exit("\n".join(errors))
    print(
        "PASS — local structure and references. HTTPS destinations were counted offline."
    )
