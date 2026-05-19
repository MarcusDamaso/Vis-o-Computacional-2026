import cv2
import numpy as np
from matplotlib import pyplot as plt

#declarando o tamanho do grafico de saida

plt.figure(figsize=(16,16))

#convertendo a imagem pra cinza

img_gs = cv2.imread('cat.jpg',0)
cv2.imwrite('gs.jpg', img_gs)

#aplicando o algoritmo canny edge detector 

edges = cv2.Canny(img_gs, 100,200)

cv2.imshow('Imagem Original',img_gs)
cv2.imshow('Canny Edges', edges)

cv2.waitKey(0)