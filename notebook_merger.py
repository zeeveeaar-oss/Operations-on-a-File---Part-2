import os

print("=== Science Notes ===")
with open("science_notes.txt", "r") as f:
    for line in f:
        print(line.strip())
print()

print("=== Math Notes ===")
with open("maths_notes.txt", "r") as f:
    for line in f:
        words = line.split()
        print(len(words), "words ->", line.strip())
print()

print("=== Merged Notes ===")
if os.path.exists("all_notes.txt"):
    print("all-notes.txt already exists - overwriting")
else:
    print("all-notes.txt not found - creating now")

content = ""
with open("science_notes.txt", "r") as f:
    content += "--- science-notes.txt ---\n"
    content += f.read() + "\n"

with open("maths_notes.txt", "r") as f:
    content += "--- maths-notes.txt ---\n"
    content += f.read() + "\n"
with open("all_notes.txt", "w") as out:
    out.write(content)
print("Saved to all_notes.txt")
print()

if os.path.exists("all_notes.txtx"):
    os.remove("all_notes.Txt")
    print("all-notes.txt deleted")
else:
    print("all-notes.txt does not exist.")
