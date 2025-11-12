import cv2
import numpy as np

caminho = "arara.jpg"
img = cv2.imread(caminho)

blur = cv2.GaussianBlur(img, (15, 15), 0)
edges = cv2.Canny(img, 100, 200)

kernel = np.array([[0, -1, 0],
                   [-1, 5, -1],
                   [0, -1, 0]])
sharpen = cv2.filter2D(img, -1, kernel)

cv2.imshow("Borrado", blur) #borrado
cv2.imshow("Bordas", edges)
cv2.imshow("Nitidez", sharpen)
cv2.waitKey(0)
cv2.destroyAllWindows()