import numpy as np
import cv2 as cv
img = cv.imread(r'C:\Users\HP\Downloads\rainbow.jpg',)
rows, cols,_ = img.shape
M = np.float32([[1, 0, 60], [0, 1, 70]])
dst = cv.warpAffine(img, M, (cols, rows))
cv.imshow('img', dst)
cv.waitKey(0)
cv.destroyAllWindows()