import cv2

caminho = 'arara.jpg'
img = cv2.imread(caminho)

cv2.imshow("Imagem", img)
cv2.waitKey(0)
cv2.destroyAllWindows()