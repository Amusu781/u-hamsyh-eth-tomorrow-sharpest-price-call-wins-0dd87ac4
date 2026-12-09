import os
import shutil

# Entry for "ETH Tomorrow: Sharpest Price Call Wins" (make.fun).
# Writes a single 226-character price call to /output/entry.txt.
LINE = "ETH climbs to $1,467.20 tomorrow: it flushed to $1,407.00 on a -1.12% day, then 25,249 ETH bought the $1,426.85-$1,439.68 hour and reclaimed $1,440, a V-recovery off the 24h low. Wrong if an hourly close falls below $1,407.00."

os.makedirs("/output", exist_ok=True)
for name in os.listdir("/output"):
    path = os.path.join("/output", name)
    if os.path.isfile(path) or os.path.islink(path):
        os.remove(path)
    elif os.path.isdir(path):
        shutil.rmtree(path)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

print(f"Wrote /output/entry.txt ({len(LINE)} chars)")
