#!/usr/bin/env python3
"""Check product pinout sections without trying to invent hardware data.

The checker deliberately reports evidence gaps instead of guessing a mapping.
It validates section structure, local image references, and the presence of a
mapping table or an explicit pending marker in both language trees.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from urllib.parse import unquote


ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
LANGS = {"zh": "引脚图", "en": "Pinout"}
PENDING = re.compile(
    r"pending|待核对|待补充|待确认|待完善|暂无|未提供|not available|"
    r"not found|not applicable|unknown|未找到|无权威|不适用|\bTBD\b|\bN/A\b",
    re.I,
)
TABLE = re.compile(r"^\|[^\n]*\|\s*\n\|\s*:?-{2,}", re.M)
IMAGE = re.compile(
    r"!\[(?P<md_alt>[^\]]*)\]\((?P<md_path>[^)\s]+)[^)]*\)"
    r"|<img\b(?P<html_attrs>[^>]*?)>",
    re.I,
)
LOCAL = re.compile(r"/products/[^\s)\"']+")
PIN_LABEL = re.compile(
    r"(?:pin|gpio|pinout|pinmap|pin diagram|pin labels|silkscreen|引脚)",
    re.I,
)
# A host-controller mapping must use the documented GPIO form.  Keep labels
# such as E-IO02 for an IO expander out of this check by excluding a preceding
# letter or hyphen.
HOST_IO_LABEL = re.compile(
    r"(?<![A-Za-z0-9_-])IO\s*0*\d+(?:\s*\.\s*0*\d+)?",
    re.I,
)
PINOUT_SOURCE_NOTE = re.compile(
    r"(?im)^\s*(?:>\s*)?(?:[-*]\s*)?(?:\*\*)?"
    r"(?:pinout source|引脚来源|source|来源|参考|reference)"
    r"(?:\*\*)?\s*[:：]"
)
PARTIAL_MAPPING_NOTE = re.compile(
    r"(?:未提供主控\s*GPIO|未提供.*映射|未标出.*GPIO|保留待核对|"
    r"remain pending verification|pending authoritative|does not provide.*GPIO|"
    r"does not provide a complete mapping|no GPIO.*(?:image|映射)|"
    r"unassigned|unlabeled GPIO)",
    re.I,
)
TECHNICAL_TOKEN = re.compile(
    r"(?i)GPIO\s*0*(\d+)"
    r"|\bIO\s*0*(\d+)\b"
    r"|\bP\s*(\d+)\.(\d+)\b"
    r"|\b0x([0-9a-f]+)\b"
    r"|(?<![A-Za-z])\d+(?:\.\d+)?(?![A-Za-z])"
)


def sections(text: str, heading: str) -> list[str]:
    """Return every top-level section body with the requested heading."""
    return [
        match.group(1)
        for match in re.finditer(
            rf"^##\s+{re.escape(heading)}\s*$([\s\S]*?)(?=^##\s|\Z)",
            text,
            re.M,
        )
    ]


def section(text: str, heading: str) -> str | None:
    """Return the first matching section for callers that need one body."""
    matches = sections(text, heading)
    return matches[0] if matches else None


def image_refs(text: str) -> list[tuple[str, str]]:
    """Return image paths and their alt text in document order."""
    found: list[tuple[str, str]] = []
    for match in IMAGE.finditer(text):
        if match.group("md_path"):
            found.append((match.group("md_path"), match.group("md_alt") or ""))
            continue
        attrs = match.group("html_attrs") or ""
        src = re.search(r"\bsrc\s*=\s*[\"']([^\"']+)[\"']", attrs, re.I)
        if not src:
            continue
        alt = re.search(r"\balt\s*=\s*[\"']([^\"']*)[\"']", attrs, re.I)
        found.append((src.group(1), alt.group(1) if alt else ""))
    return found


def image_paths(text: str) -> list[str]:
    return [path for path, _ in image_refs(text)]


def table_shapes(text: str) -> list[int]:
    """Return the number of cells in each Markdown table header."""
    lines = text.splitlines()
    shapes: list[int] = []
    for index in range(len(lines) - 1):
        header = lines[index]
        separator = lines[index + 1]
        if not header.lstrip().startswith("|"):
            continue
        if not separator.lstrip().startswith("|"):
            continue
        if not re.search(r"-{2,}", separator):
            continue
        shapes.append(len(header.split("|")[1:-1]))
    return shapes


def technical_tokens(text: str) -> list[str]:
    """Normalize pin, address, and numeric values for bilingual comparison."""
    values: set[str] = set()
    for match in TECHNICAL_TOKEN.finditer(text):
        if match.group(1):
            values.add(f"pin:{match.group(1)}")
        elif match.group(2):
            values.add(f"pin:{match.group(2)}")
        elif match.group(3):
            values.add(f"p:{int(match.group(3))}.{int(match.group(4))}")
        elif match.group(5):
            values.add(f"hex:{match.group(5).lower()}")
        else:
            values.add(f"num:{match.group(0).lstrip('0') or '0'}")
    return sorted(values)


def table_tokens(text: str) -> list[list[str]]:
    """Return normalized technical values from each table's data rows."""
    lines = text.splitlines()
    tokens: list[list[str]] = []
    index = 0
    while index < len(lines) - 1:
        header = lines[index]
        separator = lines[index + 1]
        if (
            header.lstrip().startswith("|")
            and separator.lstrip().startswith("|")
            and re.search(r"-{2,}", separator)
        ):
            rows: list[str] = []
            index += 2
            while index < len(lines) and lines[index].lstrip().startswith("|"):
                rows.append(lines[index])
                index += 1
            tokens.append(technical_tokens(" ".join(rows)))
            continue
        index += 1
    return tokens


def local_target(path: str, page: Path) -> Path | None:
    path = unquote(path)
    if path.startswith("/products/"):
        return PUBLIC / path.lstrip("/")
    if path.startswith("/") or path.startswith("http:") or path.startswith("https:"):
        return None
    # Relative image paths are resolved from the Markdown file, then mapped to
    # the public tree when they point into a product asset directory.
    candidate = (page.parent / path).resolve()
    if candidate.exists():
        return candidate
    return None


def pin_assets(rel: Path) -> list[Path]:
    image_dir = PUBLIC / "products" / rel.parent / "index" / "image"
    if not image_dir.is_dir():
        return []
    return sorted(
        p
        for p in image_dir.iterdir()
        if p.is_file() and re.search(r"(?:pin|gpio|pinout|pinmap)", p.name, re.I)
    )


def check_page(lang: str, page: Path) -> tuple[list[str], list[str], dict[str, object]]:
    text = page.read_text(encoding="utf-8", errors="ignore")
    heading = LANGS[lang]
    bodies = sections(text, heading)
    errors: list[str] = []
    warnings: list[str] = []
    stats = {"tables": 0, "images": 0, "shapes": [], "tokens": []}
    if not bodies:
        errors.append(f"{page.relative_to(ROOT)}: missing ## {heading} section")
        return errors, warnings, stats

    if len(bodies) > 1:
        errors.append(
            f"{page.relative_to(ROOT)}: duplicate ## {heading} sections "
            f"({len(bodies)} found)"
        )

    refs: list[tuple[str, str]] = []
    for body in bodies:
        body_refs = image_refs(body)
        refs.extend(body_refs)
        body_tables = len(TABLE.findall(body))
        stats["images"] += len(body_refs)
        stats["tables"] += body_tables
        stats["shapes"].extend(table_shapes(body))
        stats["tokens"].extend(table_tokens(body))

        for match in HOST_IO_LABEL.finditer(body):
            errors.append(
                f"{page.relative_to(ROOT)}: host GPIO must use GPIO<n> notation, "
                f"not {match.group(0)!r}"
            )

        if PINOUT_SOURCE_NOTE.search(body):
            errors.append(
                f"{page.relative_to(ROOT)}: Pinout section must not contain a source-note label"
            )
        for line in body.splitlines():
            if line.lstrip().startswith("|") and "`" in line:
                errors.append(
                    f"{page.relative_to(ROOT)}: Pinout table values must not use inline-code backticks"
                )

        if body_tables == 0 and not PENDING.search(body):
            errors.append(
                f"{page.relative_to(ROOT)}: Pinout section has no mapping table "
                "and no pending marker"
            )
        if body_tables and body_refs:
            table_start = TABLE.search(body)
            first_image_start = min(
                body.find(path) for path, _ in body_refs if body.find(path) >= 0
            )
            if table_start and first_image_start > table_start.start():
                errors.append(
                    f"{page.relative_to(ROOT)}: pinout image must appear before mapping tables"
                )

    for path, alt in image_refs(text):
        if not path.startswith("/products/"):
            continue
        target = local_target(path, page)
        if target is None or not target.is_file():
            errors.append(f"{page.relative_to(ROOT)}: missing local image {path}")

    for path, alt in refs:
        if not alt.strip():
            errors.append(
                f"{page.relative_to(ROOT)}: Pinout image has empty alt text ({path})"
            )

    rel = page.relative_to(ROOT / lang / "products")
    assets = pin_assets(rel)
    linked_pin = [
        (path, alt)
        for path, alt in refs
        if PIN_LABEL.search(path) or PIN_LABEL.search(alt)
    ]
    if assets and not linked_pin:
        names = ", ".join(p.name for p in assets)
        errors.append(
            f"{page.relative_to(ROOT)}: pinout asset exists but is not shown in the Pinout section ({names})"
        )
    # Boilerplate HTML comments are useful for the checker when a section is
    # empty, but they should not make every completed table look unresolved.
    visible_body = re.sub(r"<!--[\s\S]*?-->", "", "\n".join(bodies))
    pending_lines = [
        line.strip()
        for line in visible_body.splitlines()
        if PENDING.search(line) and not PARTIAL_MAPPING_NOTE.search(line)
    ]
    if pending_lines and stats["tables"]:
        warnings.append(
            f"{page.relative_to(ROOT)}: Pinout contains both mapping data and a pending note, review the note"
        )
    return errors, warnings, stats


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--strict",
        action="store_true",
        help="return a failure status for structural and local-resource errors",
    )
    args = parser.parse_args()

    all_errors: list[str] = []
    all_warnings: list[str] = []
    totals = {"zh": {"pages": 0, "tables": 0, "images": 0}, "en": {"pages": 0, "tables": 0, "images": 0}}
    by_rel: dict[str, dict[str, dict[str, object]]] = {}

    for lang, heading in LANGS.items():
        pages = sorted((ROOT / lang / "products").rglob("*.md"))
        for page in pages:
            if section(page.read_text(encoding="utf-8", errors="ignore"), heading) is None:
                continue
            totals[lang]["pages"] += 1
            errors, warnings, stats = check_page(lang, page)
            all_errors.extend(errors)
            all_warnings.extend(warnings)
            totals[lang]["tables"] += stats["tables"]
            totals[lang]["images"] += stats["images"]
            rel = str(page.relative_to(ROOT / lang / "products"))
            by_rel.setdefault(rel, {})[lang] = stats

    for rel, langs in sorted(by_rel.items()):
        if "zh" not in langs or "en" not in langs:
            missing = "zh" if "zh" not in langs else "en"
            all_errors.append(
                f"{rel}: missing {missing} counterpart for the product page"
            )
            continue
        if langs["zh"]["tables"] != langs["en"]["tables"]:
            all_errors.append(
                f"{rel}: Chinese/English Pinout table counts differ "
                f"(zh={langs['zh']['tables']}, en={langs['en']['tables']})"
            )
        if langs["zh"]["images"] != langs["en"]["images"]:
            all_errors.append(
                f"{rel}: Chinese/English Pinout image counts differ "
                f"(zh={langs['zh']['images']}, en={langs['en']['images']})"
            )
        if langs["zh"]["shapes"] != langs["en"]["shapes"]:
            all_errors.append(
                f"{rel}: Chinese/English Pinout table column shapes differ "
                f"(zh={langs['zh']['shapes']}, en={langs['en']['shapes']})"
            )
        if langs["zh"]["tokens"] != langs["en"]["tokens"]:
            all_errors.append(
                f"{rel}: Chinese/English Pinout technical values differ "
                f"(zh={langs['zh']['tokens']}, en={langs['en']['tokens']})"
            )

    print("Pinout document check")
    for lang in ("zh", "en"):
        print(
            f"  {lang}: {totals[lang]['pages']} pages, "
            f"{totals[lang]['tables']} mapping tables, "
            f"{totals[lang]['images']} Pinout images"
        )
    if all_errors:
        print(f"\nErrors ({len(all_errors)}):")
        for item in all_errors:
            print(f"- {item}")
    if all_warnings:
        print(f"\nWarnings ({len(all_warnings)}):")
        for item in all_warnings:
            print(f"- {item}")
    if not all_errors and not all_warnings:
        print("\nNo issues found.")
    return 1 if args.strict and all_errors else 0


if __name__ == "__main__":
    sys.exit(main())
