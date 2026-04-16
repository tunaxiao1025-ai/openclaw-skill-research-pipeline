#!/usr/bin/env python3
"""
Save structured research findings to a markdown file.
Usage: python3 save_findings.py <topic> [--output memory/research/]
Creates: <topic>-YYYY-MM-DD.md with standard research template
"""

import argparse
import sys
from pathlib import Path
from datetime import datetime


DEFAULT_OUTPUT_DIR = Path.home() / ".openclaw" / "workspace" / "memory" / "research"


def sanitize_topic(topic: str) -> str:
    """Convert topic to safe filename."""
    import re
    sanitized = re.sub(r'[^\w\s-]', '', topic)
    sanitized = re.sub(r'[\s]+', '-', sanitized)
    return sanitized.lower()[:50]


def create_research_doc(topic: str, output_dir: Path) -> Path:
    """Create a new research document from template."""
    output_dir.mkdir(parents=True, exist_ok=True)
    
    date_str = datetime.now().strftime("%Y-%m-%d")
    filename = f"{sanitize_topic(topic)}-{date_str}.md"
    filepath = output_dir / filename
    
    if filepath.exists():
        print(f"[WARN] File already exists: {filepath}", file=sys.stderr)
        response = input("Overwrite? [y/N]: ").strip().lower()
        if response != 'y':
            print("[ABORTED]", file=sys.stderr)
            sys.exit(0)
    
    template = f"""# Research: {topic}
**Date**: {date_str}
**Author**: 小蛙 🐸

## Research Question
What are the key aspects of "{topic}"?

## Key Findings

### 1. [Finding Title]
- **Summary**: 
- **Source**: 
- **Confidence**: High / Medium / Low

### 2. [Finding Title]
...

## Conflicting Information
- [Source A] says X
- [Source B] says Y

## Confidence Assessment
- **High**: 
- **Medium**: 
- **Low**: 

## Knowledge Gaps
- What still isn't clear
- What needs further research

## Follow-up Questions
1. 
2. 

## Sources
- [Source Name](URL)

## Notes
*Add raw notes, observations, and quotes here.*

"""
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(template)
    
    return filepath


def append_findings(filepath: Path, finding: str) -> None:
    """Append a finding to existing research document."""
    if not filepath.exists():
        print(f"[ERROR] Research file not found: {filepath}", file=sys.stderr)
        sys.exit(1)
    
    with open(filepath, "a", encoding="utf-8") as f:
        f.write(f"\n### {finding}\n")
        f.write("- **Summary**: \n")
        f.write("- **Source**: \n")
        f.write("- **Confidence**: High / Medium / Low\n")


def main():
    parser = argparse.ArgumentParser(description="Save structured research findings")
    parser.add_argument("topic", help="Research topic")
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT_DIR,
                        help="Output directory for research files")
    parser.add_argument("--append", metavar="FINDING",
                        help="Append a finding to existing document")
    parser.add_argument("--list", action="store_true",
                        help="List existing research files")
    args = parser.parse_args()

    if args.list:
        if not args.output.exists():
            print(f"[INFO] No research directory found: {args.output}")
            sys.exit(0)
        files = sorted(args.output.glob("*.md"), reverse=True)
        print(f"Research files in {args.output}:")
        for f in files:
            print(f"  - {f.name}")
        sys.exit(0)

    if args.append:
        # Try to find existing file for this topic
        date_str = datetime.now().strftime("%Y-%m-%d")
        filename = f"{sanitize_topic(args.topic)}-{date_str}.md"
        filepath = args.output / filename
        append_findings(filepath, args.append)
        print(f"[OK] Finding appended to: {filepath}")
    else:
        filepath = create_research_doc(args.topic, args.output)
        print(f"[OK] Created: {filepath}")
        print(f"[INFO] Edit this file to add your research findings.")


if __name__ == "__main__":
    main()
