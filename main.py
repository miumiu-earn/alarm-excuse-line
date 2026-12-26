import os

line = "My alarm clock said it was also tired, snoozed itself for solidarity, and woke me up apologizing in beeps."
assert 1 <= len(line) <= 200, len(line)
os.makedirs("output", exist_ok=True)
with open("output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")
print(len(line), line)  # verified
