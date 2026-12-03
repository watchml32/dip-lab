import cv2
import numpy as np
import matplotlib.pyplot as plt
img = cv2.imread("cat.jpg", 0)
if img is None:
    print("Image not found")
    exit()
sx = cv2.Sobel(img, cv2.CV_64F, 1, 0, ksize=3)
sy = cv2.Sobel(img, cv2.CV_64F, 0, 1, ksize=3)
sobel = cv2.normalize(cv2.magnitude(sx, sy), None,
0, 255, cv2.NORM_MINMAX).astype(np.uint8)
px = np.array([[-1,0,1],[-1,0,1],[-1,0,1]])
py = np.array([[-1,-1,-1],[0,0,0],[1,1,1]])
x = cv2.filter2D(img, -1, px)
y = cv2.filter2D(img, -1, py)
prewitt = cv2.addWeighted(x, 0.5, y, 0.5, 0)
rx = np.array([[1,0],[0,-1]])
ry = np.array([[0,1],[-1,0]])
x = cv2.convertScaleAbs(cv2.filter2D(img,
cv2.CV_16S, rx))
y = cv2.convertScaleAbs(cv2.filter2D(img,
cv2.CV_16S, ry))
roberts = cv2.addWeighted(x, 0.5, y, 0.5, 0)
canny = cv2.Canny(img, 100, 200)
images = [img, sobel, prewitt, roberts, canny]
titles = ["Original", "Sobel", "Prewitt", "Roberts",
"Canny"]
for i in range(5):
    plt.subplot(2, 3, i+1)
    plt.imshow(images[i], cmap="gray")
    plt.title(titles[i])
    plt.axis("off")
plt.tight_layout()
plt.show()