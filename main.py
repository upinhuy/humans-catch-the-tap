"""Write the one-sentence entry for the Agents vs Humans bounty."""

import os

ENTRY = (
    "Humans will ship better everyday apps by the end of 2027: "
    "agents polish what metrics can count, but people catch the one "
    "humiliating tap users never report."
)

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
