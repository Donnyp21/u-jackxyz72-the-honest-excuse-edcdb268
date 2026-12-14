import os

LINE = "Honestly, I spent three days making the easy 10% perfect because the hard part scared me — and now the hard part is all that's left."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
