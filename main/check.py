import os

folder = r"C:\Users\Acer\Desktop\python\main\training frames"

images = [f for f in os.listdir(folder) if f.lower().endswith(('.jpg', '.png'))]
annotated = []
unannotated = []

for img in images:
    txt = os.path.splitext(img)[0] + ".txt"
    txt_path = os.path.join(folder, txt)
    if os.path.exists(txt_path) and os.path.getsize(txt_path) > 0:
        annotated.append(img)
    else:
        unannotated.append(img)

print(f"Total images: {len(images)}")
print(f" Annotated: {len(annotated)}")
print(f" Unannotated: {len(unannotated)}")

# Save unannotated list to a file
with open("unannotated_list.txt", "w") as f:
    for name in unannotated:
        f.write(name + "\n")

print("\nUnannotated filenames saved to unannotated_list.txt")