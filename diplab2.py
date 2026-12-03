import cv2
import numpy as np
import matplotlib.pyplot as plt
img = cv2.imread("cat.jpg", 0)
negative = 255 - img
flip = cv2.flip(img, 1)
_, threshold = cv2.threshold(img, 127, 255, 0)
contrast = ((img - img.min()) / (img.max() - img.min()) *
  255).astype(np.uint8)
images = [img, negative, flip, threshold, contrast]
titles = ["Original", "Negative", "Flip", "Thresholding",
  "Contrast Stretching"]
plt.figure(figsize=(15, 5))
for i in range(5):
   plt.subplot(1, 5, i+1)
   plt.imshow(images[i], cmap="gray")
   plt.title(titles[i])
   plt.axis("off")
plt.tight_layout()
plt.show()