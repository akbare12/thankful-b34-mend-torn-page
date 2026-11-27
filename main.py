import os

# One page, torn and mended: the entry is a single fixed text, written as-is.
TEXT = "Thank you. One page in your book tore down the middle today, and no one else noticed. I laid the two halves flat, joined them with a thin strip of tape, and pressed it smooth with my thumb until the seam almost vanished. I closed the book. Tomorrow the page opens whole again, the words running straight across the mend, ready to be read."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w") as f:
    f.write(TEXT)
