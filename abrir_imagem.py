import cv2

caminho = "arara.jpg"
imagem = cv2.imread(caminho)


if imagem is None:
    print("Erro ao carregar a imagem")
else:
    print("Imagem carregada!")

    largura = 1366
    altura = 768
    imagem_red = cv2.resize(imagem,(largura, altura))

    cv2.imshow('Arara', imagem_red)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
