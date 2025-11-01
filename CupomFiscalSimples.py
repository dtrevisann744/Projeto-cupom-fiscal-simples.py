# Programa para gerar um cupom fiscal simples

from datetime import datetime

# Dicionário com os itens do cupom fiscal
produtos = {}

while True:
    # Solicita o nome, quantidade e preço do produto
    nome_produto = input(
        "Digite o nome do produto (ou 'sair' para finalizar): ")
    if nome_produto.lower() == "sair":
        break
    preco = float(input(f"Digite o preço de {nome_produto}: R$ "))
    quantidade = int(input(f"Digite aF                  quantidade de {nome_produto}: "))
    produtos[nome_produto] = {"preco": preco, "quantidade": quantidade}

# Pegando Horario e Data atual
data_hora_atual = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
total = 0

# Imprimindo o cupom fiscal
print("\n" + "=" * 50)
print("                  CUPOM FISCAL        ")
print("=" * 50)
print(f"Data/Hora: {data_hora_atual}")
print("-" * 50)
print("Item                Qtd   Preço    SubTotal")
print("-" * 50)
for nome, info in produtos.items():
    subtotal = info["preco"] * info["quantidade"]
    total += subtotal
    print(
        f"{nome:18} {info['quantidade']:>3}  R$ {info['preco']:>6.2f}  R$ {subtotal:>6.2f}"
    )
print("-" * 50)
print(f"TOTAL: R$ {total:.2f}")
print("=" * 50)
print("            Obrigado pela preferência!   ")
print("                  Volte sempre!          ")
print("=" * 50)
