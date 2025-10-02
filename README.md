# 🍕 Pizzaria do Rodrigo Neves

Este projeto é um **sistema de pedidos de pizzas via terminal**.  
Ele simula um cardápio onde o cliente pode escolher entre **pizzas salgadas e doces**, selecionar o tamanho (**P, M ou G**) e realizar múltiplos pedidos, com cálculo automático do valor total.

---

## 🚀 Funcionalidades

- Exibe o **menu completo** da pizzaria.
- Permite escolher entre:
  - Pizza Salgada (PS)
  - Pizza Doce (PD)
- Aceita os tamanhos:
  - P, M, G
- Calcula automaticamente o valor do pedido.
- Permite adicionar múltiplos pedidos.
- Mostra o valor final da compra.
- Tratamento de entradas inválidas (maiúsculas, minúsculas, opções inexistentes).
- Estrutura organizada, seguindo boas práticas do **PEP 8**.

---

## 🛠️ Estrutura do Projeto

```bash
pizzaria/
│── pizzaria/
│   ├── __init__.py
│   ├── menu.py        # Funções relacionadas ao cardápio
│   └── pedido.py      # Lógica principal dos pedidos
│
│── tests/             # Testes automatizados (opcional)
│
│── main.py            # Arquivo principal para execução
│── README.md

---

----------------Bem-vindo a Pizzaria do Rodrigo Neves----------------
------------------------------Cardápio-------------------------------
---|    Tamanho    |  Pizza Salgada(PS)   |   Pizza Doce(PD)     |---
---|       P       |      R$ 30.00        |      R$ 34.00        |---
---|       M       |      R$ 45.00        |      R$ 48.00        |---
---|       G       |      R$ 60.00        |      R$ 66.00        |---

Entre com o sabor desejado (PS/PD): ps
Entre com o tamanho desejado (P/M/G): m

Você pediu uma pizza Salgada no tamanho M: R$ 45.00
Deseja mais alguma coisa? (S/N): n

O valor total do seu pedido é: R$ 45.00
Obrigado pela preferência, volte sempre!


---
