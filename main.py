# 1% battery, last text out. — written for make.fun one-sentence project.
import os
TEXT = "Mom, I saved your last voicemail — 0:47 of you laughing. If I don't wake up, play it before you charge me."
os.makedirs("/output", exist_ok=True)
for p in ["/output/entry.txt", "/output/output.txt"]:
    open(p, "w", encoding="utf-8").write(TEXT)
open("entry.txt", "w", encoding="utf-8").write(TEXT)
open("output.txt", "w", encoding="utf-8").write(TEXT)
print(TEXT)
