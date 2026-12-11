import os

LINE = "It works because my laptop still runs MAGIC_MODE=1, a var I never committed, and it died at 11:47 while the CTO watched the demo freeze on the big screen."

out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
os.makedirs(os.path.join(out_dir, "output"), exist_ok=True)
path = os.path.join(out_dir, "output", "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
os.chmod(path, 0o644)
