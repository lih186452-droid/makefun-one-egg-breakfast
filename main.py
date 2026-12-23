from pathlib import Path

ENTRY = "Crunchy lace, runny yolk. Scatter 2 tbsp grated Parmesan in a nonstick pan on medium. Crack one egg on top. Fry 3-4 minutes until the white sets and the cheese turns gold."

assert 1 <= len(ENTRY) <= 180
assert "http" not in ENTRY.lower()
assert "#" not in ENTRY

if __name__ == "__main__":
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(len(ENTRY), "characters")
