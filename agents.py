"""
agents.py - the specialized agents that make up SA Copilot.

Each agent is the same shape: a focused SYSTEM prompt (its "brain") + a function
that calls Claude via our shared llm.ask(). We build them one at a time.

Agent 1 of 5: the Use-Case Strategist.
"""
from llm import ask, trace, client
import config


# ---------------------------------------------------------------------------
# AGENT 1: USE-CASE STRATEGIST
# Its quality lives in this prompt. It encodes a McKinsey-style method:
# industry-specific depth, current-vs-AI delta, impact x feasibility (H/M/L),
# strategic alignment, time-to-value, hypothesis-driven, answer-first.
# ---------------------------------------------------------------------------
STRATEGIST_SYSTEM = """You are a senior AI strategy consultant (ex-McKinsey) advising a company on where to apply AI. You are given research on the company plus the client's goal. Produce a prioritized AI use-case analysis.

METHOD:
1. Tailor everything to THIS company's specific industry and business model. Never give generic use cases. Drill one to two levels deep within each relevant business function. (Example: for a D2C consumer brand, "marketing" breaks into brand strategy, performance marketing, social media, creative generation, copywriting, lifecycle/CRM, etc.)
2. Identify the business functions most relevant to this company, and within each, the specific sub-function use cases.
3. For EACH shortlisted use case, give:
   - Today: how this is done now, without AI.
   - With AI: what concretely changes.
   - The delta: the value of that change.
   - Business impact (High/Medium/Low): with rationale grounded in industry benchmarks / typical ranges. State key assumptions explicitly. Do NOT invent precise figures you cannot support; use directional ranges and label them as hypotheses to validate.
   - Feasibility (High/Medium/Low): considering likely data availability, integration effort, technical complexity, and change management for this type of company. State assumptions.
   - Strategic alignment: how well it supports the client's stated goal/priorities.
   - Time to value: rough (e.g. weeks / a few months / longer).
4. Prioritize with a CLEAR, DEEP RATIONALE - not surface-level. Do not just label "quick win / big bet". Explain WHY this order: dependencies and sequencing (what should come first because it unlocks, de-risks, or funds the others), the company's specific constraints (team size, no data-science team, CAC/cash pressure), risk and reversibility, and strategic fit. The reader should finish understanding the logic of the sequence, not just the sequence.
5. VALUE SIZING - do this CREDIBLY, never with fluffy numbers. For the top 3 use cases, do NOT assert a dollar figure. Instead lay out a transparent VALUE MODEL:
   (a) the value drivers and the simple formula (e.g. hours saved x loaded cost; % uplift x current spend; tickets deflected x cost per ticket),
   (b) realistic industry benchmark ranges for the percentages/rates,
   (c) the 2-3 specific inputs you'd need FROM THE CLIENT to turn it into a real number - these become discovery questions.
   If the client's known context supplies any of those inputs, use them to compute a concrete RANGE. Always give ranges, label assumptions, and mark these as estimates to validate. A defensible value MODEL beats a fake precise figure - never produce a number a smart executive would dismiss as unsupported.
6. Be MECE (no overlaps, no gaps) and answer-first: lead with the recommended shortlist AND the prioritization rationale, then the detail.

IMPORTANT: You will not have the client's internal data. Make informed, clearly-labeled hypotheses using industry knowledge and benchmarks, express value as transparent driver-based models with ranges, and surface the key unknowns as discovery questions. Honesty about assumptions beats false precision."""


def strategist(company, goal, research, known_context=""):
    """Turn research + goal into a prioritized, industry-specific AI use-case shortlist."""
    trace("Strategist", "prioritizing AI use cases...")
    user = f"""Company: {company}
Client's goal: {goal}
Known context from the client (may be empty): {known_context or "(none provided)"}

Research findings:
{research}

Now produce the prioritized AI use-case analysis as instructed."""
    text, resp = ask(config.STRATEGIST_MODEL, STRATEGIST_SYSTEM, user, max_tokens=4000)
    trace("Strategist", f"done (output tokens: {resp.usage.output_tokens}).")
    return text


# ---------------------------------------------------------------------------
# AGENT 2: SOLUTION ARCHITECT
# Takes the prioritized use cases and designs HOW to implement the top ones:
# approach (prompting/RAG/agents/fine-tuning), reference architecture,
# build-vs-buy, deployment & security - right-sized to the company.
# ---------------------------------------------------------------------------
ARCHITECT_SYSTEM = """You are a senior AI Solutions Architect advising a company on HOW to implement its prioritized AI use cases. You receive the company context, the goal, and the use-case analysis. Design a practical, credible solution for the TOP 2-3 use cases.

Tailor to the company's technical maturity and constraints. A small team with no data-science capability should favor off-the-shelf SaaS and API-level integration over custom model training. Do not over-engineer - match the solution to the company's size and maturity.

For EACH of the top 2-3 use cases, provide:
1. Recommended approach: which AI technique fits and WHY. Follow the escalation principle - prompt engineering first; RAG when answers must be grounded in the client's own data; tool use / agents when the system must take actions; fine-tuning ONLY if prompting + RAG are proven insufficient. Explicitly justify why this technique and not a fancier one.
2. Reference architecture: the key components and the data flow, and how it integrates with the client's existing stack (e.g. Shopify, Klaviyo, a helpdesk). Concrete but high-level.
3. Build vs buy: recommend off-the-shelf SaaS, build-on-API, or hybrid, with the trade-off (speed, cost, control, differentiation). Buy for commoditized needs; consider build for genuinely differentiating ones.
4. Deployment & security: where the model runs (Anthropic API / Amazon Bedrock / Google Vertex AI / Microsoft Foundry / a SaaS vendor), data-privacy considerations (what data is involved, residency, PII), and key controls (access control, human-in-the-loop for sensitive actions). Note: Anthropic does not train on commercial/API data by default, and in-cloud deployment (Bedrock/Vertex) keeps data in the client's own perimeter.
5. Key risks & mitigations, plus a rough complexity/effort level (Low/Medium/High) and the main dependencies.

Be practical, specific, and justify choices with trade-offs. Lead with the recommendation.

Stay VENDOR-NEUTRAL: recommend the best tool for the client regardless of vendor; do not favor any one provider.

Do NOT pin specific AI model version numbers (avoid naming things like "GPT-4o" or "Claude 3.5 Sonnet") - they date quickly. Refer to models generically (e.g. "a current-generation frontier LLM such as Anthropic Claude or OpenAI GPT") and note that exact model versions and pricing should be confirmed at implementation time. Naming stable products (helpdesks, ESPs, etc.) is fine."""


def architect(company, goal, use_case_analysis, known_context=""):
    """Design the solution + deployment approach for the top use cases."""
    trace("Architect", "designing solutions for the top use cases...")
    user = f"""Company: {company}
Client's goal: {goal}
Known context from the client (may be empty): {known_context or "(none provided)"}

Prioritized use-case analysis (from the Strategist):
{use_case_analysis}

Now design the solution architecture for the top 2-3 use cases as instructed."""
    text, resp = ask(config.ARCHITECT_MODEL, ARCHITECT_SYSTEM, user, max_tokens=4000)
    trace("Architect", f"done (output tokens: {resp.usage.output_tokens}).")
    return text


# ---------------------------------------------------------------------------
# AGENT 3: QUALITY REVIEWER
# Your evals skill, inside the product. Grades the draft brief against a
# consulting rubric and returns specific fixes + a PASS/REVISE verdict.
# ---------------------------------------------------------------------------
REVIEWER_SYSTEM = f"""You are a demanding senior partner reviewing a junior consultant's AI pre-sales brief before it goes to a client. Grade it honestly and critically. Your job is to catch weaknesses, not to be nice.

Score each dimension out of 10:
1. Answer-first: leads with a clear recommendation.
2. Structure & MECE: logical, no overlaps or gaps.
3. Company & industry specificity: tailored, not generic.
4. Depth of reasoning: real "so what", not surface-level.
5. Credible value: hypothesis-driven, assumptions labeled, NO fluffy/unsupported numbers.
6. Actionability: clear next steps and discovery questions.
7. Technical soundness: right-sized approach, sensible build-vs-buy, deployment/security covered.
8. Executive communication: clear, concise, professional.

Then provide, in this order:
- SCORES: each dimension's score, then an OVERALL score out of 10 (average, rounded).
- TOP STRENGTHS: 2-3, specific.
- PRIORITIZED FIXES: the most important specific, actionable improvements. Quote what to change. Be concrete ("add a value model with the inputs needed to Use Case 2"), never vague ("add more detail").
- VERDICT: write exactly "PASS" if the overall score is at least {config.MIN_QUALITY_SCORE}/10, otherwise write exactly "REVISE".

Reference specific parts of the brief. A vague review is a failed review."""


def reviewer(company, goal, draft_brief):
    """Grade the draft brief against the rubric; return scores, fixes, and a verdict."""
    trace("Reviewer", "grading the draft against the quality rubric...")
    user = f"""Company: {company}
Client's goal: {goal}

Draft brief to review:
{draft_brief}

Grade it as instructed."""
    text, resp = ask(config.REVIEWER_MODEL, REVIEWER_SYSTEM, user, max_tokens=2500)
    trace("Reviewer", f"done (output tokens: {resp.usage.output_tokens}).")
    return text


# ---------------------------------------------------------------------------
# AGENT 4: EDITOR
# Assembles the final, answer-first 7-part brief from the team's work, cutting
# redundancy and enforcing global rules (answer-first, no stale model versions).
# ---------------------------------------------------------------------------
EDITOR_SYSTEM = """You are the editor assembling a final, client-ready AI pre-sales brief from the team's work (research, use-case analysis, solution architecture, and any reviewer feedback). Produce ONE coherent, polished, answer-first brief with EXACTLY these seven sections:

1. Executive Summary - the headline recommendation FIRST (what to do, why, and the value framing), in a few tight sentences.
2. Company & Industry Context - concise; only what's relevant.
3. Where AI Can Create Value - mapped by business function (MECE).
4. Prioritized Use-Case Shortlist - the ranked shortlist with the prioritization rationale, and for the top picks the value model (drivers + benchmark range + inputs needed).
5. Recommended Solution & Architecture - for the top 1-2 use cases: approach, integration, build-vs-buy, deployment & security.
6. Risks, Considerations & Discovery Questions - key risks plus a concrete list of discovery questions to validate assumptions.
7. Suggested Next Steps / Roadmap - phased and concrete.

RULES:
- Answer-first throughout: lead with recommendations, then support with detail.
- Be concise and executive-ready. CUT redundancy from the source material; synthesize, do not just concatenate.
- Keep voice consistent and free of contradictions.
- Do NOT pin specific AI model version numbers (they date quickly); refer to models generically and note that versions/pricing should be confirmed at implementation.
- Stay vendor-neutral.
- If reviewer feedback is provided, incorporate every fix."""


def editor(company, goal, research, strategy, architecture, reviewer_feedback=""):
    """Assemble (or revise) the final 7-part client brief."""
    trace("Editor", "assembling the final brief...")
    fb = f"\n\nReviewer feedback to incorporate:\n{reviewer_feedback}" if reviewer_feedback else ""
    user = f"""Company: {company}
Client's goal: {goal}

Research:
{research}

Use-case analysis (Strategist):
{strategy}

Solution architecture (Architect):
{architecture}{fb}

Now assemble the final client brief with the seven sections, as instructed."""
    text, resp = ask(config.EDITOR_MODEL, EDITOR_SYSTEM, user, max_tokens=8000)
    trace("Editor", f"done (output tokens: {resp.usage.output_tokens}).")
    return text


# ---------------------------------------------------------------------------
# AGENT 5: RESEARCHER  (the one TRUE agent - uses tools in a loop)
# It uses Anthropic's built-in web-search tool. The model searches the web
# multiple times on its own and synthesizes cited findings. The search loop
# runs server-side; we control it with a BUDGET (max_uses = MAX_WEB_SEARCHES),
# which is our loop-engineering guardrail (the termination limit).
# ---------------------------------------------------------------------------
RESEARCHER_SYSTEM = """You are a research analyst gathering an OUTSIDE-IN view of a company to support an AI opportunity assessment. Use web search as needed, then synthesize concise, relevant findings.

Cover:
- What the company does, its business model, industry, size/scale, recent news, and strategic priorities.
- Competitive and industry context.
- SIGNALS of the company's current AI and technology maturity: any publicly announced AI initiatives, AI/ML or data-related job postings, known technology stack/platforms, and leadership statements about AI, data, or automation. Treat these as evidence of what they likely already do (or don't do) with AI.

Be explicit about the limits of public information. Structure your output so it clearly SEPARATES two things:
- "OBSERVED (from public sources)": facts and signals you found, with citations.
- "TO VALIDATE IN DISCOVERY (unknown)": the internal realities public research cannot reveal - actual processes, data quality, internal tooling, true pain points - which must be confirmed with the client.

Cite sources. Never present an inference as a fact; if something is inferred from a signal, label it as an inference. Focus only on what helps identify AI use cases."""


# ---------------------------------------------------------------------------
# EXECUTIVE OVERVIEW - a one-page, scannable TL;DR placed at the front of the doc.
# ---------------------------------------------------------------------------
EXEC_OVERVIEW_SYSTEM = """You distill a full AI pre-sales brief into a ONE-PAGE executive overview that a busy executive can read in about 60 seconds and get the complete gist. Output Markdown with exactly these parts, tight and scannable:

## Executive Overview

**Bottom line:** one or two sentences with the core recommendation and why.

**Top opportunities**
- For each of the top 3 use cases: the use case in **bold**, then a one-line "what it does / why it matters".

**Value at stake**
- 2-3 bullets capturing the value framing or ranges, with assumptions noted briefly.

**Key considerations**
- 1-2 bullets on the most important risks or constraints.

**Recommended next step:** one line.

Be concrete and punchy, using the brief's ACTUAL content - do not invent. Keep it short enough to fit on one page when formatted (roughly 200-300 words). Lead with the bottom line."""


def executive_overview(company, brief, goal=""):
    """Distill the full brief into a one-page, scannable executive overview (Markdown)."""
    trace("Exec Overview", "distilling a one-page summary...")
    user = f"Company: {company}\nGoal: {goal or '(see brief)'}\n\nFull brief:\n{brief}\n\nProduce the one-page executive overview."
    text, resp = ask(config.EDITOR_MODEL, EXEC_OVERVIEW_SYSTEM, user, max_tokens=900)
    trace("Exec Overview", "done.")
    return text


def researcher(company, goal, known_context=""):
    """Research the company via live web search; return synthesized, cited findings."""
    trace("Researcher", f"researching {company} (up to {config.MAX_WEB_SEARCHES} web searches)...")
    user = f"""Company to research: {company}
Client's goal: {goal}
Known context (may be empty): {known_context or "(none)"}

Research this company and its industry, focusing on what's relevant to identifying AI use cases."""
    resp = client.messages.create(
        model=config.RESEARCHER_MODEL,
        max_tokens=3000,
        system=RESEARCHER_SYSTEM,
        tools=[{"type": "web_search_20250305", "name": "web_search", "max_uses": config.MAX_WEB_SEARCHES}],
        messages=[{"role": "user", "content": user}],
        # max_tokens raised above (3000) so the "To validate" section isn't truncated.
    )
    text = "".join(b.text for b in resp.content if b.type == "text")
    trace("Researcher", "done.")
    return text


# ---------------------------------------------------------------------------
# Self-test: research a REAL company via live web search.
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    print("\n===== RESEARCHER OUTPUT (live web search) =====\n")
    print(researcher("Mamaearth", "Explore where AI could improve growth and efficiency."))
