import cv2

# Load Image
image = cv2.imread("leaf.jpg")

# Resize Image
image = cv2.resize(
    image,
    (128, 128)
)

print(
    "Image Shape:",
    image.shape
)

print(
    "Preprocessing Completed"
)