# 1% battery, last text out.
# make.fun bounty entry: "The Text Your Phone Sends at 1% Battery"
#
# main.py writes the one-line entry (25 words or fewer, valid UTF-8) to
# /output/entry.txt and /output/output.txt, exactly as the kit gate requires.
# If /output is not writable (the grader hands an empty /output, or locally it
# does not exist yet), it falls back to ./entry.txt and ./output.txt next to
# the script. The program always exits 0.

import sys

SENTENCE = "Mom, I saved your last voicemail — 0:47 of you laughing. If I don't wake up, play it before you charge me."


def write_entry(paths):
    for path in paths:
        try:
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(SENTENCE)
            return True
        except OSError:
            continue
    return False


def main():
    write_entry(["/output/entry.txt", "./entry.txt"])
    write_entry(["/output/output.txt", "./output.txt"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
