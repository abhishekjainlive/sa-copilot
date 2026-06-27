"""
orchestrator.py - runs the five agents as ONE pipeline and closes the review loop.

This is a WORKFLOW (a fixed sequence of steps), with a capped revision loop:
if the Reviewer says REVISE, the Editor revises ONCE using the feedback, then we ship.
The cap (revise at most once) is the loop-engineering guardrail - it guarantees the
process always terminates.

Note: `import agents` runs agents.py top-to-bottom EXCEPT its `if __name__ == "__main__"`
block - that's why importing it here does NOT trigger the Researcher self-test.
"""
import os
import datetime
import agents
import config
from exporter import brief_to_docx
from llm import banner, trace, GREEN, YELLOW, MAGENTA


def _needs_revision(review_text):
    """Read the Reviewer's verdict (it's written at the very end as PASS or REVISE)."""
    tail = review_text.upper()[-150:]
    return "REVISE" in tail and "PASS" not in tail


def run_pipeline(company, goal, known_context=""):
    """Run all five agents end to end and return the final brief."""
    banner(f"SA COPILOT  |  {company}", MAGENTA)
    trace("Orchestrator", f"Goal: {goal}")

    banner("1/5  RESEARCHER", GREEN)
    research = agents.researcher(company, goal, known_context)

    banner("2/5  USE-CASE STRATEGIST", GREEN)
    strategy = agents.strategist(company, goal, research, known_context)

    banner("3/5  SOLUTION ARCHITECT", GREEN)
    architecture = agents.architect(company, goal, strategy, known_context)

    banner("4/5  EDITOR (assembling draft)", GREEN)
    draft = agents.editor(company, goal, research, strategy, architecture)

    banner("5/5  QUALITY REVIEWER", GREEN)
    review = agents.reviewer(company, goal, draft)
    print(review)

    # --- Closed review loop: revise at most once ---
    final = draft
    if _needs_revision(review):
        banner("REVISION  (Editor incorporates the Reviewer's feedback)", YELLOW)
        trace("Orchestrator", "Verdict was REVISE - revising once, then shipping.")
        final = agents.editor(company, goal, research, strategy, architecture,
                              reviewer_feedback=review)
    else:
        trace("Orchestrator", "Verdict was PASS - no revision needed.")

    # --- One-page executive overview (scannable TL;DR for the front of the doc) ---
    banner("EXECUTIVE OVERVIEW", GREEN)
    overview = agents.executive_overview(company, final, goal)
    print(overview)

    # --- Save the final brief so you can open/read it nicely ---
    os.makedirs("output", exist_ok=True)
    safe = "".join(c for c in company if c.isalnum() or c in " -_").strip().replace(" ", "_")
    path = os.path.join("output", f"brief_{safe}_{datetime.date.today()}.md")
    with open(path, "w", encoding="utf-8") as f:
        f.write(overview + "\n\n---\n\n" + final)

    # Also export a polished, McKinsey-style Word document (title page -> overview
    # -> full brief). Wrapped in try/except so a formatting issue can never lose
    # the brief (the .md is already saved).
    docx_path = path.rsplit(".", 1)[0] + ".docx"
    try:
        brief_to_docx(final, company, docx_path, overview=overview)
        trace("Orchestrator", f"Word doc saved to {docx_path}")
    except Exception as e:
        trace("Orchestrator", f"(Word export skipped: {e})")

    banner("FINAL BRIEF", MAGENTA)
    print(final)
    trace("Orchestrator", f"Markdown saved to {path}")
    return final


if __name__ == "__main__":
    # A full end-to-end run on a real company.
    run_pipeline(
        company="Mamaearth",
        goal="Explore where AI could improve growth and operational efficiency.",
        known_context="",
    )
