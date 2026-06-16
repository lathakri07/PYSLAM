import os

labels = r"C:\Users\Acer\Desktop\python\main\Final_Drone_Dataset\labels\train"

# Check if any label file has inner_marker (class 1)
inner_marker_files = []

for f in os.listdir(labels):
    if f.endswith(".txt"):
        path = os.path.join(labels, f)
        with open(path) as file:
            lines = file.readlines()
            for line in lines:
                if line.startswith("1 "):  # class 1 = inner_marker
                    inner_marker_files.append(f)
                    break

print(f"✅ Files with inner_marker (class 1): {len(inner_marker_files)}")
print(f"\nFirst 5 files with inner_marker:")
for f in inner_marker_files[:5]:
    print(f)