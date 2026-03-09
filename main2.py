#subtracting 2 images
import cv2

image1 = cv2.imread("pikachu.png")
image2 = cv2.imread("ash.png")
result = cv2.subtract(image1,image2)
cv2.imshow("Output",result)
cv2.waitKey(0)
cv2.destroyAllWindows()