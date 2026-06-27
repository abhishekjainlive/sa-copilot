# SA Copilot

An AI multi-agent assistant that helps solutions architects and consultants turn a **target company + a goal** into a **client-ready pre-sales brief**: research, prioritized AI use cases, a solution & deployment sketch, and discovery questions.

## How it works

SA Copilot runs a pipeline of specialized agents, each with a focused job:

1. **Researcher** — gathers current context on the company and its industry (via live web search).
2. **Use-Case Strategist** — shortlists and prioritizes AI use cases by impact x feasibility.
3. **Architect** — drafts a solution approach and a deployment/security sketch for the top use cases.
4. **Quality Reviewer** — checks the draft against a consulting-grade rubric and requests fixes.
5. **Editor** — assembles a polished, answer-first brief.

## Output

A structured brief:
1. Executive Summary
2. Company & Industry Context
3. Where AI Can Create Value (by function)
4. Prioritized Use-Case Shortlist (impact x feasibility)
5. Recommended Solution & Architecture
6. Risks, Considerations & Discovery Questions
7. Suggested Next Steps / Roadmap

Each run saves both a Markdown file and a polished, McKinsey-style **Word document** (title page, a one-page Executive Overview, and clean section dividers) to `output/`. See `examples/` for a sample brief generated for Citibank.

## Setup

1. `pip install -r requirements.txt`
2. Copy `.env.example` to `.env` and add your Anthropic API key.
3. `python run.py` (you'll be asked for a company name and a goal)

## Evaluating quality

Run `python eval.py output/brief_<company>_<date>.md` to grade a brief two ways: deterministic **code-based checks** (structure, value model, discovery questions, no stale model versions) and an **LLM-as-judge** rubric score — the same eval discipline used to decide whether an LLM system is production-ready.

## Architecture notes

The pipeline is a **workflow** (a fixed sequence of steps) that orchestrates several specialized LLM steps; the Researcher is a true **tool-using agent** (it loops over web searches with a budget). Each step is **traced** (logged) for debugging and quality review.

## Status

Work in progress — built as a hands-on project to explore multi-agent design with the Claude API.

## Tech

Python · Anthropic Claude API (with the web-search tool) · a simple orchestration workflow with per-step tracing.
