from scipy.ndimage import maximum_filter, minimum_filter
import cv2

def midpoint(img):
    maxf = maximum_filter(img, (3, 3))
    minf = minimum_filter(img, (3, 3))
    midpoint = (maxf + minf) / 2

    cv2.imshow('midpoint filter', midpoint)
    cv2.waitKey(0)


print("\n\n---Effects on S&P Noise Image with Probability 0.5---\n\n")
sp_05 = cv2.imread('rose_gray.png',cv2.IMREAD_GRAYSCALE)
midpoint(sp_05)
