import cv2
img = cv2.imread("pikachu.png")
cv2.imshow("Original",img)
Gaussian = cv2.GaussianBlur(img,(7,7),0)
cv2.imshow("Gaussian",Gaussian)
median = cv2.medianBlur(img,5)
cv2.imshow("Median",median)
bilateral = cv2.bilateralFilter(img,9,75,75)
cv2.imshow("bilateral",bilateral)

cv2.waitKey(0)
cv2.destroyAllWindows()