---
name: research-pipeline
description: >
  Systematic research workflow for gathering, analyzing, and synthesizing information
  from web searches, documents, and URLs. Use when conducting research on topics (AI news,
  investment opportunities, technology trends, market analysis), when asked to investigate
  something thoroughly, when summarizing findings from multiple sources, or when building
  structured knowledge bases. Triggers on: research, investigate, find information about,
  what's the latest on, summarize findings, deep dive, analysis of.
---

# Research Pipeline

## Overview

Systematic multi-stage research workflow: define scope → search → fetch → analyze → synthesize → save.

## Workflow

### Stage 1: Define Research Scope

Before searching, establish:
- **Primary question**: What exactly are you trying to learn?
- **Scope boundaries**: What is in/out of scope?
- **Target sources**: Academic, news, social, technical docs?
- **Depth level**: Quick scan vs. comprehensive analysis

### Stage 2: Search

Use `web_search` with targeted queries:
```
# Format: [topic] [aspect] [timeframe] [source type]
"Claude AI 4.0 features announced 2026"
"LLM benchmark comparison 2026 research paper"
"startup funding AI infrastructure 2026 Q1"
```

Multi-query strategy for comprehensive coverage:
1. Broad overview query
2. Specific sub-topic queries (3-5)
3. Contradicting/alternative viewpoints
4. Latest/most recent updates

### Stage 3: Fetch Content

Use `web_fetch` to extract readable content from promising URLs:
```
web_fetch(url=<url>, maxChars=15000)
```

Prioritize: primary sources > reputable aggregators > social讨论.

### Stage 4: Analyze & Extract

For each source, extract:
- Key claims/facts
- Supporting evidence
- Contradictions or gaps
- Source credibility (who, when, methodology)

Use `pdf` tool for PDF documents.

### Stage 5: Synthesize

Combine findings into structured notes:
- Organized by theme/topic, not by source
- Flag conflicting information
- Note confidence levels
- Identify knowledge gaps

### Stage 6: Save & Report

Save to `memory/research/<topic>-YYYY-MM-DD.md` with:
- Research question
- Key findings (organized)
- Source links
- Confidence assessment
- Follow-up questions

## Scripts

### scripts/search.py
Multi-engine search with deduplication and caching.
```bash
python3 scripts/search.py "<query>" [--num 10] [--cache]
```

### scripts/fetch_all.py
Fetch multiple URLs in parallel.
```bash
python3 scripts/fetch_all.py <url_file.txt> [--output-dir ./fetched/]
```

### scripts/summarize.py
Summarize text using local LLM or extractive method.
```bash
python3 scripts/summarize.py <text_file.txt> [--lines 20]
```

### scripts/save_findings.py
Save structured research findings.
```bash
python3 scripts/save_findings.py <topic> [--output memory/research/]
```

## Output Format

Research findings should follow this structure:

```markdown
# Research: [Topic]
**Date**: YYYY-MM-DD
**Question**: [Primary research question]

## Key Findings
### 1. [Finding Title]
- [Specific fact/claim]
- Source: [URL](link)

### 2. [Finding Title]
...

## Conflicting Information
- [Source A] says X
- [Source B] says Y

## Confidence Assessment
- **High**: [well-sourced, verified]
- **Medium**: [single source, needs verification]
- **Low**: [unverified, anecdotal]

## Knowledge Gaps
- What still isn't clear
- What needs further research

## Sources
- [Source Name](URL)
- ...
```

## Tips

- Start broad, then narrow based on what you find
- Always check publication dates — prefer recent sources for trends
- Cross-reference claims across 3+ sources for important facts
- Use `last30days` skill for Reddit/X social sentiment research
- For investment research, combine with `eastmoney-invest-advisor` skill
- Save intermediate findings frequently — research is iterative
