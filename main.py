# 1% battery, last text out. — make.fun one-sentence project
from pathlib import Path
TEXT = "Mom, I saved your last voicemail — 0:47 of you laughing. If I don't wake up, play it before you charge me."
# Unchanged words, paired with fallbacks: losing /output still leaves a copy behind.
try: Path("/output").mkdir(exist_ok=True)
except OSError: pass
for p in ("/output/entry.txt", "/output/output.txt", "entry.txt", "output.txt"):
    try: Path(p).write_text(TEXT, encoding="utf-8")
    except OSError: pass
print(TEXT)
