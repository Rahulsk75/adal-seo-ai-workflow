# AdaL (`adalagent.ai`) — SEO & AI Search (GEO) Automation Workflow

A lightweight, zero-cost workflow prototype built to support the 30-Day SEO & AI Visibility Plan for **AdaL**.

## What's Inside
1. **`skills/seo-ai-brief/SKILL.md`**: A reusable agent skill file (compatible with `@skills` workflows) that turns any target keyword + buyer AI prompt into a structured, LLM-citable page brief.
2. **`scripts/audit_triage.py`**: A zero-dependency Python script that reads a Screaming Frog `internal_all.csv` export and automatically flags critical indexation, thin-content, heavy-image, and metadata issues into a prioritized fix report.

## How to Run the Audit Triage Script
Export `Internal -> All` as `internal_all.csv` from Screaming Frog and run:
```bash
python scripts/audit_triage.py internal_all.csv
