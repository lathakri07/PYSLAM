import cv2
import os
import shutil
import numpy as np

input_folder = r"C:/Users/Acer/Desktop/python/main/unannotated"
output_folder = "rescued_data"
os.makedirs(output_folder, exist_ok=True)

aruco_dict = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_6X6_250)
aruco_params = cv2.aruco.DetectorParameters()
aruco_params.adaptiveThreshWinSizeMin = 3
aruco_params.adaptiveThreshWinSizeMax = 23
aruco_params.minMarkerPerimeterRate = 0.01
detector = cv2.aruco.ArucoDetector(aruco_dict, aruco_params)

def get_yolo_format(corners, img_w, img_h):
    pts = corners[0]
    xmin, xmax = min(pts[:, 0]), max(pts[:, 0])
    ymin, ymax = min(pts[:, 1]), max(pts[:, 1])
    bw, bh = xmax - xmin, ymax - ymin
    cx, cy = xmin + (bw / 2.0), ymin + (bh / 2.0)
    return (cx/img_w, cy/img_h, bw/img_w, bh/img_h)

def enhance_for_aruco(img):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    clahe = cv2.createCLAHE(clipLimit=2.5, tileGridSize=(8,8))
    enhanced = clahe.apply(gray)
    gaussian = cv2.GaussianBlur(enhanced, (0, 0), 2)
    sharpened = cv2.addWeighted(enhanced, 1.8, gaussian, -0.8, 0)
    return sharpened

images = [f for f in os.listdir(input_folder) if f.lower().endswith(('.jpg', '.png'))]
rescued_count = 0

print(f"Scanning {len(images)} frames in '{input_folder}'...")

for img_name in images:
    img_path = os.path.join(input_folder, img_name)
    frame = cv2.imread(img_path)
    if frame is None:
        continue

    h, w, _ = frame.shape
    processed = enhance_for_aruco(frame)
    corners, ids, _ = detector.detectMarkers(processed)

    if ids is not None:
        txt_name = os.path.splitext(img_name)[0] + ".txt"
        label_path = os.path.join(output_folder, txt_name)

        with open(label_path, "w") as f:
            for i in range(len(ids)):
                yolo_data = get_yolo_format(corners[i], w, h)
                f.write(f"0 {' '.join([f'{x:.6f}' for x in yolo_data])}\n")

        shutil.move(img_path, os.path.join(output_folder, img_name))
        rescued_count += 1

print(f"Mission Success! Rescued {rescued_count} frames.")
print(f"The remaining {len(images) - rescued_count} frames in '{input_folder}' likely require manual annotation.")