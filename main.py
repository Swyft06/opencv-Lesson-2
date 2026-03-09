#adding two images
import cv2
image1 = cv2.imread("pikachu.png")
image2 = cv2.imread("ash.png")
result = cv2.addWeighted(image2,0.5,image1,0.5,0)
cv2.imshow("Output window",result)
cv2.waitKey(0)
cv2.destroyAllWindows()
