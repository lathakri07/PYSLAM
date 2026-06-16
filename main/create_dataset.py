import os
import shutil
import random

# --- PATHS ---
src_folder = r"C:\Users\Acer\Desktop\python\main\training frames"
output_dir = r"C:\Users\Acer\Desktop\python\main\Final_Drone_Dataset"

# --- CREATE FOLDER STRUCTURE ---
for split in ["train", "val"]:
    os.makedirs(os.path.join(output_dir, "images", split), exist_ok=True)
    os.makedirs(os.path.join(output_dir, "labels", split), exist_ok=True)

# --- GET ALL ANNOTATED FRAMES ONLY ---
images = [f for f in os.listdir(src_folder) if f.lower().endswith(('.jpg', '.png'))]
annotated = []

for img in images:
    txt = os.path.splitext(img)[0] + ".txt"
    txt_path = os.path.join(src_folder, txt)
    if os.path.exists(txt_path) and os.path.getsize(txt_path) > 0:
        annotated.append(img)

print(f"Total annotated frames found: {len(annotated)}")

# --- SPLIT 80% TRAIN, 20% VAL ---
random.shuffle(annotated)
split_idx = int(len(annotated) * 0.8)
train_files = annotated[:split_idx]
val_files = annotated[split_idx:]

print(f"Train: {len(train_files)} | Val: {len(val_files)}")

# --- COPY FILES ---
for split, files in [("train", train_files), ("val", val_files)]:
    for img_name in files:
        # Copy image
        shutil.copy(
            os.path.join(src_folder, img_name),
            os.path.join(output_dir, "images", split, img_name)
        )
        # Copy label
        txt_name = os.path.splitext(img_name)[0] + ".txt"
        shutil.copy(
            os.path.join(src_folder, txt_name),
            os.path.join(output_dir, "labels", split, txt_name)
        )

# --- CREATE data.yaml ---
yaml_content = f"""path: {output_dir}
train: images/train
val: images/val

nc: 1
names: ['outer_marker']
"""
with open(os.path.join(output_dir, "data.yaml"), "w") as f:
    f.write(yaml_content)

print(f"✅ Done! Final_Drone_Dataset created at: {output_dir}")
print(f"✅ data.yaml created!")