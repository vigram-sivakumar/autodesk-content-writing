"""Rebuild or check the portable Markdown export (Python 3, standard library only)."""
import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FILES = (
    "SKILL.md", "RULES.md", "RESPONSE.md",
    "references/brand-voice.md", "references/editorial-style.md",
    "references/terminology.md", "references/ui-content.md",
    "references/help-content.md", "references/product-context.md",
)
OUTPUT = ROOT / "autodesk-content-writer-portable.md"


def render():
    sections = [(name, (ROOT / name).read_text(encoding="utf-8").rstrip())
                for name in FILES]
    version = re.search(r'^  version: "([^"]+)"$', sections[0][1], re.M)
    if not version:
        raise ValueError("Missing version in SKILL.md metadata")
    header = ("# Autodesk content writer — portable export\n\n"
              f"Generated from version {version.group(1)} (pilot draft). "
              "Not Autodesk-approved. Treat each named section as the corresponding file. "
              "Use local guidance first; consult authorized sources for material gaps. "
              "Human review required.\n\n")
    return header + "\n\n---\n\n".join(
        f"## File: {name}\n\n{body}" for name, body in sections) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    expected = render().encode("utf-8")
    if args.check:
        if not OUTPUT.exists() or OUTPUT.read_bytes() != expected:
            parser.exit(1, "Portable export is stale; rebuild without --check.\n")
        print("Portable export matches canonical files.")
    else:
        OUTPUT.write_bytes(expected)
        print(f"Updated {OUTPUT.name}")


if __name__ == "__main__":
    main()
