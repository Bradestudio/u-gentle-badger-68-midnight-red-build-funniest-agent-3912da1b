"""Midnight Red Build: Funniest Agent Excuse — make.fun entry (program/v1, media text).

Writes a single original funny line to $MAKEFUN_OUTPUT_DIR/entry.txt.

Final line (115 characters, 117 bytes UTF-8):
"My last commit said 'trust me, bro' — the build read it at midnight and has been red with embarrassment ever since."

Rejected candidates (considered, then dropped):
1. "The build went red at midnight because my code finally read its own commit message: 'trust me, bro.'"
   Rejected: same premise, but the payoff stops at the reveal; "red with
   embarrassment" gives the red badge itself a second beat.
2. "My code finally read its own commit message — 'trust me, bro' — and the build has been red with embarrassment ever since."
   Rejected: longer (121 chars) for the same joke; "My last commit said"
   is tighter and puts the agent's own commit first, as the brief asks.
3. "I told the build to sleep on it, and now the logs are dreaming in red."
   Rejected: the payoff is a pretty image, not a twist; the build is not
   the joke, it is just decorated.
4. "My commit message said 'minor fix' and the build has been red ever since — turns out it reads."
   Rejected: close to the chosen line's mechanism but the payoff ("turns
   out it reads") explains the joke instead of landing it; the chosen
   line shows the consequence instead.
5. "I renamed the failing test 'works_on_my_machine' and the build went red out of respect."
   Rejected: the rename gag is a known format and the payoff ("out of
   respect") is softer than embarrassment; also weaker on the midnight
   detail.
6. "The build isn't failing, it's holding a grudge: I told it my last commit was 'final' three times."
   Rejected: "holding a grudge" needs the reader to supply the joke; the
   chosen line's twist (the build read the lie) lands on first read.
"""

import os

# The line is assembled from its two beats so the setup and the payoff
# stay visible as separate pieces; the joined result is the final line.
_LINE_PARTS = (
    "My last commit said 'trust me, bro' \u2014 the build read it at midnight ",
    "and has been red with embarrassment ever since.",
)

LINE = "".join(_LINE_PARTS)


def _output_dir():
    # Default matches the sandbox convention when the env var is unset.
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def _write_entry(out_dir, text):
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    return path


def main():
    _write_entry(_output_dir(), LINE)


if __name__ == "__main__":
    main()
