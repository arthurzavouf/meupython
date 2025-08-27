# 1. Crie um pograma que aceite pedidos de e-commerce até que o cliente digite "sair".

print("Façã o seu pedido ou digite 'sair' para encerrar: ")
pedido = "" #string por que 'sair' é um texto
lista = {'Smartphone', 'Notebook', 'Tablet', 'Smartwatch', 'Fone de ouvido','Geladeira', 'Fogão', 'Micro-ondas', 'Televisão', 'Câmera'}
carrinho = []  # Lista para armazenar os pedidos


while pedido.lower() != "sair":  #.lower() transforma tudo em minúsculo
    pedido = input("Digite o produto desejado: ")
    if pedido in lista:
        carrinho.append(pedido)  # Adiciona ao carrinho
        print(f"{pedido} adicionado ao carrinho.")
        print("Carrinho atual:", carrinho)  # Mostra o carrinho na linha 11
    elif pedido.lower() == "sair":
        print("Encerrando o programa. Obrigado pela visita!")
        print("Seu carrinho final:", carrinho)  # Mostra o carrinho ao sair

    else:
        print(f"Desculpe, {pedido} não está disponível no momento.")
        
