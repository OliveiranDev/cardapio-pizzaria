"""
Interface do cliente da Pizzaria do Rodrigo Neves

Este programa exibe um cardápio, permite ao cliente realizar pedidos de pizzas
(salgadas e doces em diferentes tamanhos), acumula os valores e exibe o total.
"""

LARGURA_MENU = 69


def mostrar_menu():
    """Exibe o cabeçalho e o cardápio da pizzaria."""
    print("-" * LARGURA_MENU)
    print("----------------Bem-vindo à Pizzaria do Rodrigo Neves----------------")
    print("------------------------------Cardápio-------------------------------")
    print("-" * LARGURA_MENU)
    print("---|    Tamanho    |  Pizza Salgada(PS)   |   Pizza Doce(PD)     |---")
    print("---|       P       |      R$ 30.00        |      R$ 34.00        |---")
    print("---|       M       |      R$ 45.00        |      R$ 48.00        |---")
    print("---|       G       |      R$ 60.00        |      R$ 66.00        |---")
    print("-" * LARGURA_MENU)


def obter_sabor():
    """Solicita e valida o sabor escolhido pelo cliente."""
    while True:
        sabor = input("\nEntre com o sabor desejado (PS/PD): ").upper()
        if sabor in ("PS", "PD"):
            return sabor
        print("Sabor inválido, tente novamente.")


def obter_tamanho():
    """Solicita e valida o tamanho escolhido pelo cliente."""
    while True:
        tamanho = input("Entre com o tamanho desejado (P/M/G): ").upper()
        if tamanho in ("P", "M", "G"):
            return tamanho
        print("Tamanho inválido, tente novamente.\n")


def calcular_valor(sabor: str, tamanho: str) -> float:
    """Retorna o valor da pizza conforme sabor e tamanho."""
    tabela_precos = {
        "PS": {"P": 30.0, "M": 45.0, "G": 60.0},
        "PD": {"P": 34.0, "M": 48.0, "G": 66.0},
    }
    return tabela_precos[sabor][tamanho]


def main():
    """Executa o fluxo principal do sistema da pizzaria."""
    while True:
        mostrar_menu()
        total_pedido = 0.0

        while True:
            sabor = obter_sabor()
            tamanho = obter_tamanho()
            valor = calcular_valor(sabor, tamanho)

            nome_sabor = "Salgada" if sabor == "PS" else "Doce"
            print(f"\nVocê pediu uma pizza {nome_sabor} no tamanho {tamanho}: R$ {valor:.2f}\n")

            total_pedido += valor

            while True:
                mais_pedido = input("Deseja mais alguma coisa? (S/N): ").upper()
                if mais_pedido == "S":
                    break
                elif mais_pedido == "N":
                    print(f"\nO valor total do seu pedido é: R$ {total_pedido:.2f}")
                    print("\nObrigado pela preferência, volte sempre!\n")
                    break
                else:
                    print("Resposta inválida. Digite S para sim ou N para não.")

            if mais_pedido == "N":
                break


if __name__ == "__main__":
    main()
