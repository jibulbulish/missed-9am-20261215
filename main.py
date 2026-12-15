# SPDX-License-Identifier: MIT
import os

LINE = "Sorry I missed the 9 call: I joined last week's link at 8:55, gave my update, then asked the empty room for questions."

assert 1 <= len(LINE) <= 120 and LINE.strip()

path = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
with open(path, "w", encoding="utf-8") as f:
    f.write(LINE)
