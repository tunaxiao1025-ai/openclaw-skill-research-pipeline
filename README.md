# Research Pipeline Skill

Systematic multi-stage research workflow for gathering, analyzing, and synthesizing information from web searches, documents, and URLs.

## Overview

This skill transforms OpenClaw into a systematic research assistant. It provides structured workflows, reusable scripts, and templates for conducting thorough research on any topic—from AI news and investment opportunities to technology trends and market analysis.

## Features

- **Structured Workflow**: 6-stage research pipeline (Define → Search → Fetch → Analyze → Synthesize → Save)
- **Web Search Integration**: Multi-query strategy for comprehensive coverage
- **Content Fetching**: Extract and process content from URLs and PDFs
- **Extractive Summarization**: Python-based summarization without external APIs
- **Structured Output**: Consistent research document format
- **Source Evaluation**: Guide for assessing credibility

## Usage

### Via OpenClaw Chat

```
research <topic>
```

Example:
```
research "Claude AI 4.0 capabilities and benchmark performance 2026"
```

### Using the Workflow Directly

1. Define your research question
2. Search with targeted queries
3. Fetch promising URLs with `web_fetch`
4. Extract and analyze key findings
5. Synthesize into structured notes
6. Save using the provided template

## Scripts

| Script | Purpose |
|--------|---------|
| `search.py` | Multi-engine search with caching |
| `fetch_all.py` | Batch fetch multiple URLs |
| `summarize.py` | Extractive text summarization |
| `save_findings.py` | Create/save research documents |

### Examples

```bash
# Save a new research document
python3 scripts/save_findings.py "LLM Benchmark Analysis"

# List existing research files
python3 scripts/save_findings.py "" --list

# Summarize a text file
python3 scripts/summarize.py fetched/article.txt --lines 30

# Fetch multiple URLs from a list
python3 scripts/fetch_all.py urls.txt --output-dir ./fetched/
```

## File Structure

```
research-pipeline/
├── SKILL.md                 # Main skill definition
├── README.md                # This file
├── agents/
│   └── openai.yaml          # OpenAI model configuration
├── references/
│   └── source-evaluation.md  # Source credibility guide
├── scripts/
│   ├── search.py             # Web search with caching
│   ├── fetch_all.py          # Batch URL fetcher
│   ├── summarize.py          # Text summarization
│   └── save_findings.py      # Research document manager
└── assets/
    └── research-template.md # Markdown research template
```

## Research Document Format

```markdown
# Research: [Topic]
**Date**: YYYY-MM-DD

## Research Question
What exactly are you trying to learn?

## Key Findings
### 1. [Finding]
- Summary, source, confidence level

## Conflicting Information
Different sources say different things

## Confidence Assessment
- High: well-sourced, verified
- Medium: single source, needs verification
- Low: unverified, anecdotal

## Knowledge Gaps
What still isn't clear

## Sources
- [Link](URL)
```

## Tips

- Start broad, then narrow based on findings
- Cross-reference important claims across 3+ sources
- Always check publication dates
- Save intermediate findings frequently
- For social sentiment, combine with `last30days` skill
- For investment research, combine with `eastmoney-invest-advisor` skill
