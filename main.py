import os
os.makedirs("/output", exist_ok=True)
line = "Your session has expired. So has my patience, my unsaved work, and the version of me that still believed in autosave. Log in again."
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")
