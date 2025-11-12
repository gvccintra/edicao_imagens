import cv2

caminho = "arara.jpg"

imagem = cv2.imread(caminho)
cinza = cv2.cvtColor(imagem, cv2.COLOR_BGR2GRAY)

cv2.imshow('Cinza',cinza)
cv2.waitKey(0)
cv2.destroyAllWindows()