import cv2
import numpy as np

image = cv2.imread("pikachu.png")
cv2.imshow("Original img",image)
kernal = np.ones((3,3),np.uint8)
print(kernal)
result = cv2.erode(image,kernal)
kernal2 = np.ones((5,5),np.uint8)
result2 = cv2.erode(image,kernal2)
cv2.imshow("Result 1",result)
cv2.imshow("Result 2",result2)
cv2.waitKey(0)
cv2.destroyAllWindows()
