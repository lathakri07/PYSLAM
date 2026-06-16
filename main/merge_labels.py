import os
import shutil
import zipfile

# --- PATHS ---
zip_path = r"C:\Users\Acer\Downloads\Inner_Marker_Annotation.zip"  # your downloaded zip
extract_folder = r"C:\Users\Acer\Desktop\python\main\cvat_inner_extracted"
training_labels = r"C:\Users\Acer\Desktop\python\main\Final_Drone_Dataset\labels\train"

# Step 1: Extract the zip
os.makedirs(extract_folder, exist_ok=True)
with zipfile.ZipFile(zip_path, 'r') as z:
    z.extractall(extract_folder)
print("✅ Extracted!")

# Step 2: Copy all .txt labels into training labels folder
copied = 0
for root, dirs, files in os.walk(extract_folder):
    for file in files:
        if file.endswith(".txt") and file not in ["obj.names", "train.txt"]:
            src = os.path.join(root, file)
            dst = os.path.join(training_labels, file)
            shutil.copy(src, dst)
            copied += 1

print(f"✅ Merged {copied} new inner_marker labels into training dataset!")