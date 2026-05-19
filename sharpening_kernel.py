import numpy as np
import cv2
#criando o sharpening kernel a soma de todos os valores tem que ser = 1

kernel_sharpening = np.array([[-1,-1,-1],
                              [-1,9,-1 ],
                              [-1,-1,-1]])
sp_05 = cv2.imread('rose_gray.png',0)
sharpened_img = cv2.filter2D(sp_05, -1, kernel_sharpening)


cv2.imshow('filtro aplicado',sharpened_img)
cv2.waitKey(0)