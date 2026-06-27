"""
llm.py - the shared engine every agent uses to talk to Claude, plus simple tracing.

We build this ONCE so no agent has to repeat the API plumbing. That principle is
called DRY (Don't Repeat Yourself): one place to call Claude, one place to change
how we call it, one place to add logging.
"""
import time
from dotenv import load_dotenv
import anthropic

load_dotenv()                    # reads your .env file -> makes ANTHROPIC_API_KEY available
client = anthropic.Anthropic()   # the connection to Claude (finds the key automatically)


# --- Terminal prettiness ---------------------------------------------------
# ANSI color codes: special sequences the terminal renders as color/style,
# so traces and section headers are easy to scan. Wrapped in helpers below.
RESET = "\033[0m"; BOLD = "\033[1m"; DIM = "\033[2m"
CYAN = "\033[36m"; GREEN = "\033[32m"; YELLOW = "\033[33m"; BLUE = "\033[34m"; MAGENTA = "\033[35m"


def banner(title, color=BLUE):
    """Print a clear, colored section divider so output sections stand apart."""
    line = "=" * 64
    print(f"\n{BOLD}{color}{line}\n  {title}\n{line}{RESET}\n")


def ask(model, system, user, max_tokens=1500):
    """Send one message to Claude and return (reply_text, full_response).

    Every single-step agent (Strategist, Architect, Reviewer, Editor) calls this.
    The Researcher does its own web-search loop but reuses the same 'client' above.
    """
    resp = client.messages.create(
        model=model,
        max_tokens=max_tokens,
        system=system,
        messages=[{"role": "user", "content": user}],
    )
    # Claude's reply can contain several "blocks"; keep just the text ones.
    text = "".join(b.text for b in resp.content if b.type == "text")
    return text, resp


def trace(agent_name, message):
    """Print a timestamped, COLORED line so we can WATCH the pipeline work (observability)."""
    ts = time.strftime('%H:%M:%S')
    print(f"{DIM}{ts}{RESET} {BOLD}{CYAN}{agent_name}{RESET} {DIM}|{RESET} {message}")


# Running 'python3 llm.py' directly executes this self-test, which proves the whole
# chain works: .env loaded -> key valid -> client connects -> call succeeds.
if __name__ == "__main__":
    banner("LLM SELF-TEST", GREEN)
    trace("llm-test", "calling Claude to verify setup...")
    text, resp = ask("claude-sonnet-4-6", "You are concise.", "Say hello in exactly five words.")
    print(f"\n{BOLD}Claude said:{RESET} {text}\n")
    trace("llm-test", f"OK - tokens in/out = {resp.usage.input_tokens}/{resp.usage.output_tokens}")
    banner("DONE", GREEN)
