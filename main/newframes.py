import os
import shutil

src = r"C:\Users\Acer\Desktop\python\main\training frames"
dst = r"C:\Users\Acer\Desktop\python\main\CVAT_New_Frames\images"

os.makedirs(dst, exist_ok=True)

all_images = sorted([f for f in os.listdir(src) if f.startswith('frame_')])

# Get frames from 11666 to 13232
target = [f for f in all_images if f >= "frame_11666.jpg" and f <= "frame_13232.jpg"]

for img in target:
    shutil.copy(os.path.join(src, img), os.path.join(dst, img))

print(f"✅ Copied {len(target)} frames to CVAT_New_Frames!")