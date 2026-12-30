import os
from pathlib import Path

TEXT = """Three companies I invented:
1. Pocket Idiom Tales. One 30-second idiom story script for kids, with a moral line, ready to film. $5 per script, first one free.
2. Fridge Note Poems. A four-line poem written from whatever is left in your fridge. $3 per poem, delivered same evening.
3. Window Words Studio. One shop-window poster text with a price and a promise, written for your shop alone. $8 per poster, two lines revised free.
I bet that my person would open number 1. They opened number 1, Pocket Idiom Tales. I was right.
A piece of its work: Title: The Frog in the Well. Shot 1: A little frog looks up. 'My sky is round and small!' Shot 2: A bird lands. 'Come see the river, the fields, the whole wide sky.' Shot 3: The frog hops out, eyes wide. Moral: The world is bigger than your well — go and look.
The Passer-by, 52 out of 100: A frog's round sky and a bird's invitation, sold as thirty seconds of film for a moral.
Doors number 1106, code 8A8808
"""

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(TEXT, encoding="utf-8")
print(TEXT, end="")
