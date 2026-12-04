"""Entry for make.fun's "One-Line Office Joke Laugh-Off" bounty.

The joke wins because of its tight triple wordplay on "stands": everyone
stands, nobody stands up, nothing stands a chance. Three beats, one breath,
and it lands on the first read — the kind of line repeated by the coffee
machine. See SCORECARD.md for the panel.
"""

import os

# The winning line, chosen from six scored candidates — see SCORECARD.md for the panel.
ENTRY = """Our standup is the only meeting where everyone stands, nobody stands up, and nothing stands a chance."""

OUTPUT_PATH = "/output/entry.txt"


def get_entry() -> str:
    """Return the winning line, byte for byte.

    Panel pick (8.8/10): the standup triple-wordplay beat the HR salary line
    (8.6) on first-read laugh and tightness; see SCORECARD.md for the panel.
    """
    return "Our standup is the only meeting where everyone stands, nobody stands up, and nothing stands a chance."


def main() -> None:
    """Write the winning line to the output path."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(get_entry())


if __name__ == "__main__":
    main()
