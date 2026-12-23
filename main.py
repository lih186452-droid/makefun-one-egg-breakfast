import os
from pathlib import Path

line = "Crisp Parmesan lace, runny yolk. Scatter 2 tbsp grated Parmesan in a nonstick pan over medium heat. Crack one egg on top and fry until the white sets and the edges turn gold."
assert len(line) <= 180 and "http" not in line.lower() and "#" not in line
assert line.splitlines() == [line]

output = Path(os.environ.get("EGG_OUTPUT_DIR", "/output")) / "entry.txt"
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(line + "\n", encoding="utf-8")
print(line)
print(f"{len(line)} characters")
