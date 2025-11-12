import cv2

caminho = "arara.jpg"
imagem = cv2.imread(caminho)

h,w = imagem.shape[:2]
crop = imagem[int(h*0.25):int(h*0.75), int(w*0.25):int(w*0.75)]

cv2.imshow('Cortar', crop)
cv2.waitKey(0)
cv2.destroyAllWindows()
