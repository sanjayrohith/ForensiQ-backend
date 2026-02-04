import cv2
import numpy as np

def analyze_visual(file_path):
    try:
        img = cv2.imread(file_path)
        if img is None:
            return neutral()

        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        laplacian_var = cv2.Laplacian(gray, cv2.CV_64F).var()

        risk = 0.0
        flags = []

        if laplacian_var < 100:
            flags.append("Low image sharpness (possible recompression)")
            risk = 0.6

        return {
            "module": "visual",
            "risk_score": risk,
            "flags": flags,
            "details": {
                "laplacian_variance": laplacian_var
            }
        }
    except:
        return neutral()

def neutral():
    return {
        "module": "visual",
        "risk_score": 0.0,
        "flags": [],
        "details": {}
    }
