import os

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

# 178 characters; the entry gate allows 1–180 characters.
SENTENCE = 'Pan-fry the boiled noodles in smoking-hot oil until the edges turn golden and shatter crisp, then drown them in the steaming broth so every bite crackles between crunch and silk.'

with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(SENTENCE)
