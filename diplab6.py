import cv2
img = cv2.imread("cat.jpg")
if img is None:
    print("Image not found")
    exit()
h, w = img.shape[:2]
M = cv2.getRotationMatrix2D((0, 0), 0, 1)
M[0, 2], M[1, 2] = 100, 50
translated = cv2.warpAffine(img, M, (w, h))
scaled = cv2.resize(img, None, fx=1.5, fy=1.5)
M = cv2.getRotationMatrix2D((w//2, h//2), 45, 1)
rotated = cv2.warpAffine(img, M, (w, h))
shrunk = cv2.resize(img, None, fx=0.5, fy=0.5)
zoomed = cv2.resize(img, None, fx=2, fy=2)
def show(name, image):
    cv2.imshow(name, cv2.resize(image, (400, 300)))
show("Original", img)
show("Translation", translated)
show("Scaling", scaled)
show("Rotation", rotated)
show("Shrinking", shrunk)
show("Zooming", zoomed)
cv2.waitKey(0)
cv2.destroyAllWindows()
