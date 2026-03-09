#image resizing
import cv2
img = cv2.imread("pikachu.png")
cv2.imshow("Original img",img)
result = cv2.resize(img,(500,250))
result2 = cv2.resize(img,(250,500))
cv2.imshow("Wide img",result)
cv2.imshow("Tall img",result2)

cv2.waitKey(0)
cv2.destroyAllWindows()