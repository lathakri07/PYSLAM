import os
import shutil


# --- CONFIGURATION (Using Relative Paths to avoid "Path Not Found" errors) ---
# Since you are running the script from D:\MJ\flight data 250526\training frames
src_img_dir = "main/Final_Drone_Dataset/images/train"
src_lbl_dir = "main/Final_Drone_Dataset/labels/train"
output_dir = "CVAT_Batch_Landing"


# Create output structure
os.makedirs(os.path.join(output_dir, "images"), exist_ok=True)
os.makedirs(os.path.join(output_dir, "labels"), exist_ok=True)


# Check if the source directory exists before proceeding
if not os.path.exists(src_img_dir):
    print(f"Error: Could not find {os.path.abspath(src_img_dir)}")
    print("Please ensure the 'Final_Drone_Dataset' folder is inside your current directory.")
else:
    # Get all images sorted
    all_images = sorted([f for f in os.listdir(src_img_dir) if f.endswith(('.jpg', '.png'))])


    # Calculate the last 35% (approx 5m to 0m)
    total_frames = len(all_images)
    start_index = int(total_frames * 0.65)
    landing_frames = all_images[start_index:]


    print(f"Total frames found: {total_frames}")
    print(f"Copying {len(landing_frames)} frames for CVAT (5m to 0m phase)...")


    for img_name in landing_frames:
        # Copy Image
        shutil.copy(os.path.join(src_img_dir, img_name), os.path.join(output_dir, "images", img_name))
       
        # Copy existing Label (Outer Marker)
        lbl_name = os.path.splitext(img_name)[0] + ".txt"
        lbl_path = os.path.join(src_lbl_dir, lbl_name)
        if os.path.exists(lbl_path):
            shutil.copy(lbl_path, os.path.join(output_dir, "labels", lbl_name))


    print(f"Done! Your CVAT upload folder is ready at: {os.path.abspath(output_dir)}")
