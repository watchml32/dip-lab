import cv2
import numpy as np
import matplotlib.pyplot as plt
img = cv2.imread("cat.jpg", 0)
if img is None:
    print("Image not found")
    exit()
f = np.fft.fftshift(np.fft.fft2(img))
magnitude = 20 * np.log(np.abs(f) + 1)
rows, cols = img.shape
crow, ccol = rows//2, cols//2
r = 30
low = np.zeros((rows, cols), np.uint8)
cv2.circle(low, (ccol, crow), r, 1, -1)
high = 1 - low
low_img = np.abs(np.fft.ifft2(np.fft.ifftshift(f * low)))
high_img = np.abs(np.fft.ifft2(np.fft.ifftshift(f *
  high)))
low_img = cv2.normalize(low_img, None, 0, 255,
  cv2.NORM_MINMAX).astype(np.uint8)
high_img = cv2.normalize(high_img, None, 0, 255,
  cv2.NORM_MINMAX).astype(np.uint8)
images = [img, magnitude, low, low_img, high, high_img]
titles = ["Original", "FFT Spectrum", "Low Pass Mask",
        "Low Pass Output", "High Pass Mask", "High PasssOutput"]
for i in range(6):
    plt.subplot(2, 3, i+1)
    plt.imshow(images[i], cmap="gray")
    plt.title(titles[i])
    plt.axis("off")
plt.tight_layout()
plt.show()
