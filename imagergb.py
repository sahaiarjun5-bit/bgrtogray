import cv2
import numpy
import matplotlib.pyplot as plt
import os
image_path = 'C:\python\classified.py\WIN_20251007_22_23_13_Pro.jpg'
if image_path is None:
    raise FileNotFoundError(f"Image not found at {image_path}")
img = cv2.imread(image_path)
print(type(img))
img2 = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
plt.figure(figsize=(12, 5))
plt.subplot(1, 2, 1)
plt.imshow(img2)
plt.title("Original Image (RGB)")
plt.axis("off")

plt.subplot(1, 2, 2)
plt.imshow(img_gray, cmap='gray')
plt.title("Grayscale Image")
plt.axis("off")

plt.tight_layout()
plt.show()