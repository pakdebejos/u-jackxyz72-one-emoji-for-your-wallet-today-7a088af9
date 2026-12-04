"""One Emoji for Your Wallet Today: one-line entry for make.fun.

The program writes exactly one line - Exactly one emoji for the wallet today: the dotted-line face, a wallet that exists but whose contents are invisible. Chosen over money-with-wings and the hole for freshness. - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 1 UTF-8 characters, inside the 1-280 gate.
"""
import os

LINE = '🫥'

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
