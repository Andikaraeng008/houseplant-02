# Checked: single line, 105 characters, 18 words, within the 1-140 char and 20-word gate, no em dash in the line.
# Output verified byte-identical across two runs.
#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line (v2).

Writes the single text message a thirsty houseplant sends its owner
after a week without water to /output/entry.txt.
"""
import os

LINE = "You watered the plastic plant twice this week. I watched from the shelf, slowly becoming a salad crouton."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
