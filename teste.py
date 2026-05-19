import cv2

img = cv2.imread('rose.png')

blue , green, red = cv2.split(img)

print("Image Properties")
print("- Number of Pixels: " + str(img.size))
print("- Shape/Dimensions: " + str(img.shape))

img_grayscale = cv2.imread('rose.png',cv2.IMREAD_GRAYSCALE)

cv2.imshow('image',red)
cv2.waitKey(0)
cv2.imshow('image',blue)
cv2.waitKey(0)
cv2.imshow('image',green)
cv2.waitKey(0)
cv2.imshow('image',img_grayscale)
cv2.waitKey(0)
cv2.imwrite('rose_gray.png',img_grayscale)


