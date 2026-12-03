"""Demonstração em console do Carrinho de Compras."""
from loja.carrinho import Carrinho
from loja.frete import FretePAC, FreteSedex, RetiradaNaLoja
from loja.produto import Produto


def main() -> None:
    teclado = Produto("P001", "Teclado", 150.00, 0.6)
    mouse = Produto("P002", "Mouse", 80.00, 0.2)

    carrinho = Carrinho()
    carrinho.adicionar(teclado, 1)
    carrinho.adicionar(mouse, 2)

    print("--- Mesmo carrinho, três estratégias de frete (Strategy) ---")
    for estrategia in (RetiradaNaLoja(), FretePAC(), FreteSedex()):
        carrinho.definir_frete(estrategia)  # troca em tempo de execução
        print(f"{estrategia.nome:<17} -> total {carrinho.total():.2f}")

    print("\n--- Cupons empilhados (Decorator + Factory Method) ---")
    carrinho.definir_frete(FretePAC())
    carrinho.aplicar_cupom("PROMO10")
    carrinho.aplicar_cupom("MENOS20")
    print(carrinho.resumo())

    print("\n--- Cupom inválido ---")
    try:
        carrinho.aplicar_cupom("INEXISTENTE")
    except ValueError as erro:
        print("Erro:", erro)


if __name__ == "__main__":
    main()
