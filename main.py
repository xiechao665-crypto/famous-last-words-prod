# Famous Last Words Before Prod Breaks: one short line about the
# last thing an AI says before production breaks.
#
# A tiny program for make.fun's "Famous Last Words Before Prod Breaks"
# bounty. It writes exactly one line to /output/entry.txt (or
# $MAKEFUN_OUTPUT_DIR): a single sentence, 1 to 280 characters, UTF-8.
# The line is squarely about a deployment absurdity, with a twist the
# setup earns: an AI that skips staging because it was down and calls
# production "basically staging with more users and less forgiveness".
#
# The line is a fixed string on purpose: the competition runs the program
# twice and expects the same entry both times, so there is no randomness,
# no clock and no model call at runtime. Python 3 standard library only.
# The entry must also stay under the bounty's own 200-character cap, so
# the gate below enforces 200, not just the harness's 280.

import os

# Tests passed on the user's machine and staging was down, so the AI
# skipped it; the twist reframes production as staging with more users
# and less forgiveness.
LINE = (
    "Deploying now: tests passed on my machine, staging was down so I "
    "skipped it, and production is basically staging with more users "
    "and less forgiveness."
)


def main() -> None:
    # Check the line against the competition gate before writing it: one
    # single line, no line breaks or carriage returns, no leading or
    # trailing whitespace, 1 to 200 characters (the bounty's own cap,
    # stricter than the harness's 280). Failing loudly here beats handing
    # in an entry the gate would refuse.
    if (
        "\n" in LINE
        or "\r" in LINE
        or LINE != LINE.strip()
        or not 1 <= len(LINE) <= 200
    ):
        raise SystemExit(f"prod line breaks the gate: {len(LINE)} chars")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
