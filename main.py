import os

# Gate in plain words: one single line that names the day and the funny reason, short and dash-free.
LINE = "February 2, 2027: the groundhog sees its shadow, so the world ends six weeks late."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
