"""
run.py - the command-line entry point for SA Copilot.
Run:  python3 run.py
It asks for a company and a goal, then runs the full multi-agent pipeline.
"""
from orchestrator import run_pipeline
from llm import banner, MAGENTA

banner("SA COPILOT", MAGENTA)
print("Generate a client-ready AI pre-sales brief for any company.\n")

company = input("Company name> ").strip()
goal = input("Client's goal (press Enter for a sensible default)> ").strip()
known = input("Any known context about them? (optional, Enter to skip)> ").strip()

if not company:
    raise SystemExit("Need a company name. Exiting.")

if not goal:
    goal = "Explore where AI could create the most value across the business."

run_pipeline(company, goal, known)
