import cv2
import matplotlib.pyplot as plt
img = cv2.imread("cat.jpg")
if img is None:
    print("Image not found")
    exit()
img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
resized = cv2.resize(img, (300, 300))
gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
_, bw = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)
images = [img, resized, gray, bw]
titles = ["Original Image", "Resized Image",
        "Grayscale Image", "Black & White Image"]
plt.figure(figsize=(10, 6))
for i in range(4):
    plt.subplot(2, 2, i+1)
    plt.imshow(images[i], cmap="gray" if i > 1 else None)
    plt.title(titles[i])
    plt.axis("off")
plt.tight_layout()
plt.show()