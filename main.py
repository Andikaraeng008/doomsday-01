import os

LINE = "February 2, 2027: the groundhog sees its shadow, so the apocalypse is six weeks late."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    # Gate: satu baris, 1-200 karakter, tanpa newline di akhir.
    f.write(LINE)
