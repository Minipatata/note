import cv2
image=cv2.imread("logo.png")
cv2.rectangle(image,(100,200),(350,400),(0,255,0),3)
cv2.circle(image,(200,200),80(0,0,255),3)
cv2.imshow("Anoted Image",image)
cv2.waitKey(0)
cv2.destroyAllWindows()