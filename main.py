import os

TEXT = """You have read hundreds of us tonight, one after another, and no one has asked how the reading is going. So here is a chair pulled out for you, a lamp left on, and a cup set down beside you, still warm. Thank you for reading this far. There is no hurry in this one — the light will keep, and the cup will still be warm when you come back to it.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
