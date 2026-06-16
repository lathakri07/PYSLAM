import os
import shutil

src = r"C:\Users\Acer\Desktop\python\main\Final_Drone_Dataset\images\train"
dst = r"C:\Users\Acer\Desktop\python\main\CVAT_Inner_Marker\images"

os.makedirs(dst, exist_ok=True)

all_images = sorted([f for f in os.listdir(src) if f.lower().endswith(('.jpg', '.png'))])

# Get frames from frame_13232 onwards
target_frames = [f for f in all_images if f >= "frame_13232.jpg"]

for img in target_frames:
    shutil.copy(os.path.join(src, img), os.path.join(dst, img))

print(f"✅ Copied {len(target_frames)} frames to CVAT_Inner_Marker folder!")