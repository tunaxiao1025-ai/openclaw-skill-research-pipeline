#!/usr/bin/env python3
"""
Extractive text summarization - extracts most salient sentences.
Usage: python3 summarize.py <text_file.txt> [--lines 20]
"""

import argparse
import sys
import re
from pathlib import Path


def extract_sentences(text: str) -> list[str]:
    """Split text into sentences."""
    # Simple sentence splitting
    sentence_endings = re.compile(r'(?<=[.!?])\s+')
    sentences = sentence_endings.split(text)
    return [s.strip() for s in sentences if s.strip()]


def score_sentence(sentence: str, keywords: set[str]) -> float:
    """Score a sentence by keyword density and position."""
    words = sentence.lower().split()
    if not words:
        return 0.0
    
    # Keyword density
    keyword_hits = sum(1 for w in words if w in keywords)
    density = keyword_hits / len(words)
    
    # Position bonus (first sentences often important)
    # Length penalty (too short or too long is less valuable)
    length_score = 1.0 if 10 <= len(words) <= 40 else 0.5
    
    return density * length_score


def extractive_summarize(text: str, num_lines: int = 20) -> str:
    """Extract top N most important sentences."""
    sentences = extract_sentences(text)
    if len(sentences) <= num_lines:
        return text
    
    # Extract keywords from title/first paragraph
    first_para = sentences[0] if sentences else ""
    title_words = set(re.findall(r'\b[a-z]{4,}\b', first_para.lower()))
    common_words = {
        'that', 'this', 'with', 'from', 'they', 'have', 'been', 
        'were', 'will', 'would', 'could', 'should', 'their', 'there',
        'which', 'what', 'when', 'where', 'about', 'after', 'more'
    }
    keywords = title_words - common_words
    
    # Score all sentences
    scored = [(score_sentence(s, keywords), i, s) for i, s in enumerate(sentences)]
    scored.sort(key=lambda x: (-x[0], x[1]))
    
    # Take top N, sorted by original position for coherent reading
    top = scored[:num_lines]
    top.sort(key=lambda x: x[1])
    
    return "\n\n".join(s[2] for s in top)


def main():
    parser = argparse.ArgumentParser(description="Extractive text summarization")
    parser.add_argument("text_file", help="Text file to summarize")
    parser.add_argument("--lines", type=int, default=20, 
                        help="Target number of output lines/sentences")
    parser.add_argument("--output", type=Path, help="Output file (default: stdout)")
    args = parser.parse_args()

    text_file = Path(args.text_file)
    if not text_file.exists():
        print(f"[ERROR] File not found: {text_file}", file=sys.stderr)
        sys.exit(1)

    with open(text_file, encoding="utf-8", errors="replace") as f:
        text = f.read()

    summary = extractive_summarize(text, args.lines)
    
    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(summary)
        print(f"[DONE] Summary saved to: {args.output}", file=sys.stderr)
    else:
        print(summary)


if __name__ == "__main__":
    main()
