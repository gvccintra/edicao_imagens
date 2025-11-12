import cv2

caminho = "arara.jpg"
img = cv2.imread(caminho)

resized = cv2.resize(img, (600, 600))

cv2.imshow("Redimensionada", resized)
cv2.waitKey(0)
cv2.destroyAllWindows()