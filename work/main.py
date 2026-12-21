import os
s = "Mom, I saved your last voicemail — 0:47 of you laughing. If I don't wake up, play it before you charge me."
try:
    os.makedirs("/output", exist_ok=True)
    open("/output/entry.txt", "w", encoding="utf-8").write(s); open("/output/output.txt", "w", encoding="utf-8").write(s)
except OSError:
    open("entry.txt", "w", encoding="utf-8").write(s); open("output.txt", "w", encoding="utf-8").write(s)
raise SystemExit(0)
