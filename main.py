import os

# Revised: shorter, blink punchline kept.
text = "I didn't oversleep; my alarm and I had a 7 a.m. staring contest and it blinked first."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(text + "\n")
print(text)
