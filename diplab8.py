import cv2
import numpy as np
import matplotlib.pyplot as plt
img = cv2.imread("cat.jpg", 0)
if img is None:
  print("Image not found")
  exit()
low = cv2.blur(img, (5, 5))
kernel = np.array([[-1,-1,-1], [-1,8,-1], [-1,-1,-1]])
high = cv2.filter2D(img, -1, kernel)
images = [img, low, high]
titles = ["Original", "Low Pass", "High Pass"]
for i in range(3):
  plt.subplot(1, 3, i+1)
  plt.imshow(images[i], cmap="gray")
  plt.title(titles[i])
  plt.axis("off")
plt.tight_layout()
plt.show()