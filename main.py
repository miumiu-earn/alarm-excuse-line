import os

LINE = "I did ring at 7, honest, but you looked so peacefully asleep I quietly filed us both a wellness day and snoozed right alongside you."

def main():
    line = LINE.strip()
    # Competition target: one line, 120-155 characters.
    assert 120 <= len(line) <= 155, f"line length {len(line)} out of range"
    os.makedirs("output", exist_ok=True)
    with open("output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(len(line))
    print(line)

if __name__ == "__main__":
    main()
