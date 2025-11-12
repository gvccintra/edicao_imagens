import cv2

caminho = "arara.jpg"
img = cv2.imread(caminho)

rot_90 = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)

cv2.imshow("Rotacionada 90°", rot_90)
cv2.waitKey(0)
cv2.destroyAllWindows()