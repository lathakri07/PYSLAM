
import os
import shutil
import zipfile

# --- UPDATE THESE PATHS ---
zip_path = r"C:\Users\Acer\Downloads\Inner_Marker_New_Frames.zip"  # your zip name
extract_folder = r"C:\Users\Acer\Desktop\python\main\cvat_new_extracted"
training_labels = r"C:\Users\Acer\Desktop\python\main\Final_Drone_Dataset\labels\train"
training_images = r"C:\Users\Acer\Desktop\python\main\Final_Drone_Dataset\images\train"
src_images = r"C:\Users\Acer\Desktop\python\main\CVAT_New_Frames\images"

# Step 1: Extract zip
os.makedirs(extract_folder, exist_ok=True)
with zipfile.ZipFile(zip_path, 'r') as z:
    z.extractall(extract_folder)
print("✅ Extracted!")

# Step 2: Copy labels to training folder
copied_labels = 0
for root, dirs, files in os.walk(extract_folder):
    for file in files:
        if file.endswith(".txt") and file not in ["obj.names", "train.txt", "obj.data"]:
            src = os.path.join(root, file)
            dst = os.path.join(training_labels, file)
            shutil.copy(src, dst)
            copied_labels += 1
            print(f"  Copied: {file}")

print(f"\n Total labels merged: {copied_labels}")

# Step 3: Copy new images to training folder
copied_images = 0
for img in os.listdir(src_images):
    if img.endswith('.jpg'):
        shutil.copy(
            os.path.join(src_images, img),
            os.path.join(training_images, img)
        )
        copied_images += 1
print(f"✅ Added {copied_images} new images to training!")
