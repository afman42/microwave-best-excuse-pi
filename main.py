from pathlib import Path

text = "I left your lasagna cold because the carousel ticket doesn't include heat"
assert text.strip()
assert 1 <= len(text) <= 280
assert "\n" not in text and "\r" not in text

output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(text, encoding="utf-8")
