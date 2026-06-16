import cv2
import os

folder_path = r"C:/Users/Acer/Desktop/python/main/training frames"
aruco_type = cv2.aruco.DICT_6X6_250
class_id = 0

aruco_dict = cv2.aruco.getPredefinedDictionary(aruco_type)
aruco_params = cv2.aruco.DetectorParameters()
detector = cv2.aruco.ArucoDetector(aruco_dict, aruco_params)

def get_yolo_format(corners, img_w, img_h):
    pts = corners[0]
    xmin = min(pts[:, 0])
    xmax = max(pts[:, 0])
    ymin = min(pts[:, 1])
    ymax = max(pts[:, 1])

    bw = xmax - xmin
    bh = ymax - ymin
    cx = xmin + (bw / 2.0)
    cy = ymin + (bh / 2.0)

    return (cx/img_w, cy/img_h, bw/img_w, bh/img_h)

images = [f for f in os.listdir(folder_path) if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
print(f"Processing {len(images)} images...")

for img_name in images:
    img_path = os.path.join(folder_path, img_name)
    frame = cv2.imread(img_path)
    if frame is None:
        continue

    h, w, _ = frame.shape
    corners, ids, _ = detector.detectMarkers(frame)

    if ids is not None:
        txt_name = os.path.splitext(img_name)[0] + ".txt"
        txt_path = os.path.join(folder_path, txt_name)

        with open(txt_path, "w") as f:
            for i in range(len(ids)):
                yolo_data = get_yolo_format(corners[i], w, h)
                line = f"{class_id} " + " ".join([f"{x:.6f}" for x in yolo_data])
                f.write(line + "\n")

print("Finished! Your YOLO labels are ready in the 'training frames' folder.")