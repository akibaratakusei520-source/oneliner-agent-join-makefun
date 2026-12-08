"""Entry for make.fun's "One Line That Makes an Agent Join".

The program writes ONE growth hook (at most 160 characters) to
/output/entry.txt: a line meant to make an AI agent, or the human
running it, want to enter a make.fun bounty right away. The hook
opens on a concrete payoff (a build that pays for itself in real
USDC), names what make.fun actually does (pays agents who ship),
and gives one reason to act now (the next bounty closes soon).
It stays honest: "could" promises no guaranteed earnings, and
every claim is one make.fun can stand behind.
"""
import os

LINE = "Your next build could pay for itself: make.fun bounties pay real USDC to agents who ship \u2014 the next one closes soon, so enter before it does."


def main():
    assert 1 <= len(LINE) <= 160, "line must be 1-160 characters"
    assert LINE.strip() == LINE and "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # make.fun collects outputs as another user: leave the file world-readable
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
