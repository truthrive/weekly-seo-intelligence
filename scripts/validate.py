"""Validate the portable skill and the shared documentation contract."""

import re
import subprocess
from pathlib import Path
from urllib.parse import unquote, urlsplit

from markdown_it import MarkdownIt
from skills_ref import validate


ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = Path("skills/weekly-seo")
SKILL = SKILL_DIR / "SKILL.md"
SOURCES = SKILL_DIR / "references/sources.md"
VERIFICATION = SKILL_DIR / "references/verification.md"
TEMPLATE = SKILL_DIR / "assets/report-template.md"
SAMPLE = Path("examples/sample-report.md")
ENGLISH = Path("PROMPT.en.md")
VIETNAMESE = Path("PROMPT.md")

REQUIRED = (
    SKILL, SOURCES, VERIFICATION, TEMPLATE, SAMPLE, ENGLISH, VIETNAMESE,
    Path("README.md"), Path("CHANGELOG.md"), Path("LICENSE"),
    Path("docs/installation.md"), Path("docs/scheduling.md"), Path("docs/release.md"),
)
COMMANDS = [
    "/weekly-seo", "/weekly-seo [topic]", "/weekly-seo [days]",
    "/weekly-seo [topic] [days]", "/weekly-seo help",
]
TOPICS = [
    "seo", "geo", "aeo", "ai-search", "technical", "content", "local",
    "ecommerce", "automation", "research",
]
LABELS = ["Confirmed", "Research-backed", "Observed", "Early"]
REPORT_SECTIONS = [
    "Executive Summary", "Weekly Updates", "Research & Insights",
    "Action Plan", "Strategic Takeaways", "Research Limitations",
]
SOURCE_GROUPS = [
    "Official", "Industry news", "Data and research",
    "Academic", "Experts", "Social and community",
]
VIETNAMESE_SOURCE_GROUPS = [
    "Chính thức", "Tin ngành", "Dữ liệu và nghiên cứu",
    "Học thuật", "Chuyên gia", "Mạng xã hội và cộng đồng",
]


def expect(path, description, actual, expected):
    if actual != expected:
        raise ValueError(f"{path}: {description}\n  Expected: {expected}\n  Found: {actual}")


def section(text, heading):
    pattern = rf"(?m)^## {re.escape(heading)}[ \t]*$\n(.*?)(?=^#{{1,2}} |\Z)"
    match = re.search(pattern, text, re.DOTALL)
    return match.group(1) if match else ""


def ordered_items(text):
    return re.findall(r"(?m)^(\d+)\. \*\*([^*\n]+)\*\* — (.+)$", text)


def numbered(items):
    return [(str(index), name) for index, name in enumerate(items, start=1)]


def source_groups(path, text, expected_names):
    rows = ordered_items(text)
    expect(path, "source group names and order", [(n, name) for n, name, _ in rows],
           numbered(expected_names))
    # Parenthetical descriptions may be translated. The source names must match.
    return [re.sub(r" \([^()]*\)", "", entries).removesuffix(".").split(", ")
            for _, _, entries in rows]


def headings(tokens):
    return [(token.tag, tokens[index + 1])
            for index, token in enumerate(tokens) if token.type == "heading_open"]


def heading_anchors(tokens):
    anchors = set()
    for _, inline in headings(tokens):
        text = "".join(child.content for child in inline.children or []
                       if child.type in {"text", "code_inline", "image"})
        slug = re.sub(r"[^\w\- ]", "", text.lower()).replace(" ", "-")
        anchor = slug
        suffix = 0
        while anchor in anchors:
            suffix += 1
            anchor = f"{slug}-{suffix}"
        anchors.add(anchor)
    return anchors


def validate_links(documents):
    anchors = {path: heading_anchors(tokens) for path, tokens in documents.items()}
    skill_targets = set()
    errors = []
    checked = 0
    for path, tokens in documents.items():
        for token in tokens:
            for child in token.children or []:
                if child.type == "link_open":
                    href = child.attrGet("href")
                elif child.type == "image":
                    href = child.attrGet("src")
                elif path == SKILL and child.type == "code_inline" and child.content.startswith(
                    ("assets/", "references/", "scripts/")
                ):
                    href = child.content
                else:
                    continue
                url = urlsplit(href)
                if url.scheme or url.netloc:
                    continue
                checked += 1
                destination = unquote(url.path)
                if not destination:
                    target = ROOT / path
                elif destination.startswith("/"):
                    target = ROOT / destination.lstrip("/")
                else:
                    target = ROOT / path.parent / destination
                target = target.resolve()
                location = f"{path}:{token.map[0] + 1}" if token.map else str(path)
                if not target.is_relative_to(ROOT) or not target.exists():
                    errors.append(f"{location}: broken local link {href}")
                    continue
                relative = target.relative_to(ROOT)
                if url.fragment and relative in anchors and unquote(url.fragment) not in anchors[relative]:
                    errors.append(f"{location}: missing heading anchor {href}")
                if path == SKILL and not destination.startswith("/"):
                    skill_targets.add(relative)
    for resource in (SOURCES, VERIFICATION, TEMPLATE):
        if resource not in skill_targets:
            errors.append(f"{SKILL}: missing relative link to {resource}")
    if errors:
        raise ValueError("\n".join(errors))
    return checked


def validate_content(text, documents):
    for path, topic_prefix in ((ENGLISH, "Topics are"), (VIETNAMESE, "Các chủ đề gồm"),
                               (SKILL, "Topics are")):
        topic_line = next((line for line in text[path].splitlines()
                           if line.startswith(topic_prefix + " ")), "")
        expect(path, "supported topics and order", re.findall(r"`([^`]+)`", topic_line), TOPICS)
        commands = [line for token in documents[path] if token.type == "fence"
                    for line in token.content.splitlines() if line.startswith("/weekly-seo")]
        expect(path, "command forms", commands, COMMANDS)

    canonical_sources = source_groups(SOURCES, text[SOURCES], SOURCE_GROUPS)
    for platform in ("LinkedIn", "X", "Reddit"):
        if platform not in canonical_sources[-1]:
            raise ValueError(f"{SOURCES}: social and community group is missing {platform}")

    labels_pattern = r"(?m)^- \*\*([^*\n]+)\*\* "
    expect(VERIFICATION, "evidence labels", re.findall(labels_pattern, text[VERIFICATION]), LABELS)
    for path, sources_heading, report_heading, group_names in (
        (ENGLISH, "Trusted sources", "Report structure", SOURCE_GROUPS),
        (VIETNAMESE, "Nguồn đáng tin cậy", "Cấu trúc báo cáo", VIETNAMESE_SOURCE_GROUPS),
    ):
        actual_sources = source_groups(path, section(text[path], sources_heading), group_names)
        expect(path, "sources match the canonical library", actual_sources, canonical_sources)
        expect(path, "evidence labels", re.findall(labels_pattern, text[path]), LABELS)
        reports = ordered_items(section(text[path], report_heading))
        expect(path, "report sections", [(n, name) for n, name, _ in reports],
               numbered(REPORT_SECTIONS))

    for path in (ENGLISH, VIETNAMESE, TEMPLATE):
        expect(path, "action priorities", sorted(set(re.findall(r"\bP[0-9]+\b", text[path]))),
               ["P0", "P1", "P2"])

    expected_headings = [f"{n}. {name}" for n, name in numbered(REPORT_SECTIONS)]
    for path in (TEMPLATE, SAMPLE):
        expect(path, "report headings", [inline.content for tag, inline in headings(documents[path])
                                         if tag == "h2"], expected_headings)


def main():
    missing = [str(path) for path in REQUIRED if not (ROOT / path).is_file()]
    if missing:
        raise ValueError("Missing required files: " + ", ".join(missing))

    errors = validate(ROOT / SKILL_DIR)
    if errors:
        raise ValueError(f"{SKILL}:\n" + "\n".join(errors))

    files = subprocess.check_output(
        ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard", "--", "*.md"],
        cwd=ROOT,
    ).decode("utf-8").split("\0")
    text = {path: (ROOT / path).read_text(encoding="utf-8")
            for path in sorted({Path(name) for name in files if name})}
    markdown = MarkdownIt("commonmark").enable("table")
    documents = {path: markdown.parse(body) for path, body in text.items()}
    checked_links = validate_links(documents)
    validate_content(text, documents)
    print(f"Validated {len(documents)} Markdown files and {checked_links} local links.")
    print("Agent Skills metadata, required assets, and shared content checks passed.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        raise SystemExit(str(error)) from None
