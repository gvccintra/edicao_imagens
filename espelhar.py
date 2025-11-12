import cv2

espelhar = "arara.jpg"
imagem = cv2.imread(espelhar)

flip_h = cv2.flip(imagem, 1)
flip_v = cv2.flip(imagem, 0)

cv2.imshow("x", flip_h)
cv2.imshow("y", flip_v)
cv2.waitKey(0)
cv2.destroyAllWindows()
