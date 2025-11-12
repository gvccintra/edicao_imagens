import os
import sys

# Adiciona as subpastas ao path para permitir importação
sys.path.append(os.path.join(os.getcwd(), "abrir_imagem"))
sys.path.append(os.path.join(os.getcwd(), "converter_cinza"))
sys.path.append(os.path.join(os.getcwd(), "rotacionar"))
sys.path.append(os.path.join(os.getcwd(), "espelhar"))
sys.path.append(os.path.join(os.getcwd(), "redimensionar"))
sys.path.append(os.path.join(os.getcwd(), "cortar"))
sys.path.append(os.path.join(os.getcwd(), "filtros"))
sys.path.append(os.path.join(os.getcwd(), "salvar"))
sys.path.append(os.path.join(os.getcwd(), "visualizar"))

# Importações dos módulos
import abrir_imagem
import converter_cinza
import rotacionar
import espelhar
import redimensionar
import cortar
import filtro
import salvar
import visualizar_imagem


def menu():
    print("\n===== MENU - PROCESSAMENTO DE IMAGENS =====")
    print("1 - Abrir imagem")
    print("2 - Converter para cinza")
    print("3 - Rotacionar imagem")
    print("4 - Espelhar imagem")
    print("5 - Redimensionar imagem")
    print("6 - Cortar imagem (Crop)")
    print("7 - Aplicar filtros")
    print("8 - Salvar imagem")
    print("9 - Visualizar imagem")
    print("0 - Sair")
    return input("Escolha uma opção: ")


if __name__ == "__main__":
    while True:
        op = menu()

        if op == "1":
            abrir_imagem.run()
        elif op == "2":
            converter_cinza.run()
        elif op == "3":
            rotacionar.run()
        elif op == "4":
            espelhar.run()
        elif op == "5":
            redimensionar.run()
        elif op == "6":
            cortar.run()
        elif op == "7":
            filtro.run()
        elif op == "8":
            salvar.run()
        elif op == "9":
            visualizar_imagem.run()
        elif op == "0":
            print("Saindo...")
            break
        else:
            print("Opção inválida, tente novamente!")