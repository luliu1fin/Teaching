"""Inline the master source list into each camp brief's footnotes.

Before: each brief has footnotes like `[^1]: Sources [N1]` that point to 05-sources.md.
After: each brief has `[^1]: <full source text>` — self-contained.
"""
from pathlib import Path
import re

BASE = Path(__file__).parent
SOURCES_FILE = BASE / "05-sources.md"
BRIEFS = [
    BASE / "01-camp-netflix.md",
    BASE / "02-camp-wbd.md",
    BASE / "03-camp-paramount.md",
]

# Parse sources.md into {N1: "...", N2: "..."} mapping.
def parse_sources(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    # Entries look like: **[N1]** Netflix Investor Relations...
    pattern = re.compile(r"^\*\*\[(N\d+)\]\*\*\s+(.+?)(?=\n\*\*\[N\d+\]\*\*|\n##|\n---|\Z)",
                         re.DOTALL | re.MULTILINE)
    sources = {}
    for m in pattern.finditer(text):
        key = m.group(1)
        body = m.group(2).strip()
        # Collapse internal whitespace, keep URLs
        body = re.sub(r"\s*\n\s*", " ", body)
        sources[key] = body
    return sources


def expand_footnotes(brief_text: str, sources: dict) -> str:
    """Replace `[^N]: Sources [Nx], [Ny]` with the expanded source text."""
    def replace(match):
        label = match.group(1)
        refs = re.findall(r"\[(N\d+)\]", match.group(2))
        if not refs:
            return match.group(0)
        expanded_parts = []
        for ref in refs:
            if ref in sources:
                expanded_parts.append(sources[ref])
            else:
                expanded_parts.append(f"[source {ref} not found]")
        combined = " · ".join(expanded_parts)
        return f"[^{label}]: {combined}"

    # Match lines like: [^1]: Sources [N1], [N2]
    # or: [^1]: Sources [N1]
    # or: [^1]: General industry observation; see [N22] for ...
    pattern = re.compile(r"^\[\^(\w+)\]:\s*(.+?)$", re.MULTILINE)

    def smart_replace(match):
        label = match.group(1)
        body = match.group(2)
        # Find all [Nxx] refs in the body
        refs = re.findall(r"\[(N\d+)\]", body)
        if not refs:
            # No source refs -- leave as-is (e.g. inline commentary footnote)
            return match.group(0)
        # If the body is just "Sources [N1], [N2]" or similar pattern, replace wholesale
        if re.match(r"^Sources\s+\[N\d+\](?:[,\s·]*\[N\d+\])*\s*$", body):
            expanded_parts = [sources.get(r, f"[source {r} not found]") for r in refs]
            combined = " · ".join(expanded_parts)
            return f"[^{label}]: {combined}"
        # Otherwise: this is a commentary footnote that references a source;
        # expand the refs inline as parentheticals.
        expanded_body = body
        for ref in refs:
            replacement = sources.get(ref, ref)
            expanded_body = expanded_body.replace(f"[{ref}]", f"({replacement})")
        return f"[^{label}]: {expanded_body}"

    return pattern.sub(smart_replace, brief_text)


def main():
    sources = parse_sources(SOURCES_FILE)
    print(f"Loaded {len(sources)} source entries from {SOURCES_FILE.name}")

    for brief in BRIEFS:
        text = brief.read_text(encoding="utf-8")
        new_text = expand_footnotes(text, sources)
        if new_text != text:
            brief.write_text(new_text, encoding="utf-8")
            print(f"  updated {brief.name}")
        else:
            print(f"  no change: {brief.name}")


if __name__ == "__main__":
    main()
