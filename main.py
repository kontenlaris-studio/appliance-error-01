"""The Funniest Honest Appliance Error — make.fun entry.

One line: the boiler's honest error message. It heats the water, the
human takes a 40-minute shower, then blames the boiler for the cold —
so the boiler has started keeping receipts. The error code format is
the joke's delivery mechanism: a fault report that reads like a
grievance filed with evidence.
"""

import os

LINE = (
    "BOILER FAULT 03: I heat the water, you take a 40-minute shower, "
    "then blame me for the cold. I have kept receipts since Tuesday."
)


def main() -> None:
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
