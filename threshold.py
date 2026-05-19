import cv2

img = cv2.imread('pretoebranco.png',0)
print((img.size))
#perform binary threshold on the iamge with T = 125
r,threshold = cv2.threshold(img, 125,255, cv2.THRESH_BINARY)
print((img.size))
cv2.imshow('Pos threshold',threshold)

cv2.waitKey(0)