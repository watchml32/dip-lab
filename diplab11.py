import cv2
import numpy as np
import matplotlib.pyplot as plt
img = cv2.imread("cat.jpg", 0)
if img is None:
    print("Image not found")
    exit()
_, binary = cv2.threshold(img, 127, 255,
  cv2.THRESH_BINARY)
kernel = np.ones((5, 5), np.uint8)
erosion = cv2.erode(binary, kernel, iterations=1)
dilation = cv2.dilate(binary, kernel, iterations=1)
images = [binary, erosion, dilation]
titles = ["Original Binary", "Erosion", "Dilation"]
for i in range(3):
    plt.subplot(1, 3, i+1)
    plt.imshow(images[i], cmap="gray")
    plt.title(titles[i])
    plt.axis("off")
plt.tight_layout()
plt.show()