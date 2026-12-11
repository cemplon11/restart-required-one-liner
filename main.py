import os

LINE = (
    "Restart required. Yes, I saw the unsaved pitch deck, the 40 tabs, and the "
    "client joining in 4 minutes — that's exactly why I picked now. "
    "[Restart now] [Remind me mid-Q&A]"
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
