import os

ENTRY = """Crispy Peanut-Banana Tortilla (3 ingredients, 4 min)
Need: 1 tortilla (60g), 2 tbsp salted peanut butter (32g), 1 ripe banana (100g).
1. Spread peanut butter edge to edge: it is glue and salt—no butter, no extra salt. Banana in 5mm coins over one half.
2. Fold in half, press rim shut. Dry pan, medium heat, 90 seconds a side, pressing once: crisp blistered shell, molten peanut butter, jammy banana.
3. Rest 60 seconds so filling sets; cut in two. Tortilla cracking? Warm it 10 seconds first. Make two: my brother audits the pan at 2:04, steals half, complains his got less banana.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
