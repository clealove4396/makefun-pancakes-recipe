"""Entry for: One-Line Recipe for the Perfect Pancakes

Writes the one-line entry to /output/entry.txt (199 of at most 200 characters).
Falls back to ./output/entry.txt only where /output cannot be created (local runs).
"""

import os

# The recipe is deliberately kept as one unbroken sentence for the contest.
# Parentheses carry the flour-to-liquid ratio so the quantities stay memorable.
# Nothing here formats or decorates the text; the file receives it verbatim.
ENTRY = (
    "Stir 200g flour, 2 tsp baking powder, ½ tsp soda, 240ml buttermilk, "
    "1 egg, 30g brown butter, salt (5:6); rest 10 min; medium-low pan, "
    "flip when bubbles pop/edges set, lid 30s—steam tall, never press."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = os.path.join("/output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
