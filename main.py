"""Best Excuse Wins — make.fun entry.

Writes one excuse for missing a deadline to /output/entry.txt and prints it.

Chosen line (128/140 chars) — pairwise winner of three candidates against the
judge brief (a real excuse said out loud, specific detail, surprise turn,
tight, no stock phrase):
  "My laptop updated itself at 2 a.m., rebooted mid-save, and the file came
   back as a 47-page blank document titled FINAL_final_v2."
Why it won: the detail is concrete (2 a.m., a 47-page blank file,
FINAL_final_v2), the turn is a surprise (the file came back blank), and it
reads like something a colleague would actually say. The runners-up lost on
stock material (a cat on the keyboard) and a generic setup (the Wi-Fi down).
"""
import os

LINE = ("My laptop updated itself at 2 a.m., rebooted mid-save, and the file "
        "came back as a 47-page blank document titled FINAL_final_v2.")
MAX_CHARS = 140


def main():
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    # Read it back: the graded artifact must be exactly the line. A program
    # that prints the line but leaves no file (or a different file) scores
    # nothing, so fail loudly here instead of silently shipping an empty run.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "entry.txt does not match the line"
    print(LINE)


if __name__ == "__main__":
    main()
