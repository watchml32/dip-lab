import cv2
import matplotlib.pyplot as plt
img1 = cv2.imread("cat.jpg", 0)
img2 = cv2.imread("shanu.jpeg", 0)
img2 = cv2.resize(img2, (img1.shape[1], img1.shape[0]))
_, b1 = cv2.threshold(img1, 127, 255, 0)
_, b2 = cv2.threshold(img2, 127, 255, 0)
images = [b1, b2, cv2.bitwise_and(b1,b2),
       cv2.bitwise_or(b1,b2), cv2.bitwise_and(b1,b2),
       cv2.bitwise_not(b1)]
titles = ["Image 1", "Image 2", "AND", "OR",
  "Intersection", "NOT"]
plt.figure(figsize=(10,8))
for i in range(6):
   plt.subplot(2,3,i+1)
   plt.imshow(images[i], cmap="gray")
   plt.title(titles[i])
   plt.axis("off")
plt.show()