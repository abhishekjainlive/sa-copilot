"""
config.py - all the settings for SA Copilot in one place.

Keeping configuration separate from logic is a standard practice: when you want
to change a model or a limit, you edit it HERE, not by hunting through the code.
"""

# Which Claude model each agent uses.
# All Sonnet for now (the balanced default). Cost note: simple steps like the
# Editor could later use the cheaper Haiku to save money - a real tuning lever.
RESEARCHER_MODEL = "claude-sonnet-4-6"
STRATEGIST_MODEL = "claude-sonnet-4-6"
ARCHITECT_MODEL  = "claude-sonnet-4-6"
REVIEWER_MODEL   = "claude-sonnet-4-6"
EDITOR_MODEL     = "claude-sonnet-4-6"

# Loop-engineering guardrail: the most web searches the Researcher may run
# before it must stop and work with what it has found.
MAX_WEB_SEARCHES = 5

# Quality bar: the Quality Reviewer must give a brief at least this score
# (out of 10) before the Editor finalizes it; otherwise it requests one revision.
MIN_QUALITY_SCORE = 8
