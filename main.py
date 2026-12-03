import os

# Doomsday entry: one line, 82 characters, date plus joke, plain ASCII, no dash.
LINE = "February 2, 2027: the groundhog sees its shadow, so the world ends six weeks late."

os.makedirs("/output", exist_ok=True)
# Single write, no extra newline at the end, so the file holds exactly the one line.
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
