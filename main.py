"""Write the houseplant's long-memory note to /output/entry.txt.

Deterministic, offline, no secrets. The note is a single line spoken
in the first person by Fern, the houseplant, to the person who named
her and then forgot to water her: polite on the surface, keeping count
underneath. It is written to the entry file exactly as written.
"""

import os

# One line, 136 characters: a name (Fern), a number (23 days), a prop
# (brown tips), and a twisted closer. The em dash is U+2014; the
# string is kept verbatim so the entry file matches it byte for byte.
ENTRY = (
    "You named me Fern and watered me twice in 23 days. "
    "My brown tips have started keeping count \u2014 don't worry, "
    "I'll remember for both of us."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
