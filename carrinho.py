from dataclasses import dataclass

from loja.cupons import CatalogoCupons, FabricaCupom, Precificavel, ValorMercadorias
from loja.formatacao import reais
from loja.frete import EstrategiaFrete, RetiradaNaLoja
from loja.produto import Produto


@dataclass
class ItemCarrinho:
    produto: Produto
    quantidade: int

    def subtotal(self) -> float:
        return round(self.produto.preco * self.quantidade, 2)

    def peso(self) -> float:
        return self.produto.peso_kg * self.quantidade


class Carrinho:
    def __init__(self, catalogo: CatalogoCupons | None = None) -> None:
        self._itens: list[ItemCarrinho] = []
        self._estrategia_frete: EstrategiaFrete = RetiradaNaLoja()
        self._cupons: list[tuple[str, FabricaCupom, float]] = []
        self._catalogo = catalogo or CatalogoCupons()

    # ---- itens
    def adicionar(self, produto: Produto, quantidade: int = 1) -> None:
        if quantidade <= 0:
            raise ValueError("A quantidade deve ser maior que zero.")
        self._itens.append(ItemCarrinho(produto, quantidade))

    def subtotal(self) -> float:
        return round(sum(i.subtotal() for i in self._itens), 2)

    def peso_total(self) -> float:
        return sum(i.peso() for i in self._itens)

    # ---- frete (Strategy)
    def definir_frete(self, estrategia: EstrategiaFrete) -> None:
        self._estrategia_frete = estrategia

    def valor_frete(self) -> float:
        if not self._itens:
            return 0.0
        return self._estrategia_frete.calcular(self.peso_total())

    # ---- cupons (Factory Method + Decorator)
    def aplicar_cupom(self, codigo: str) -> None:
        codigo = codigo.strip().upper()
        if any(c[0] == codigo for c in self._cupons):
            raise ValueError(f"Cupom já aplicado: {codigo}")
        fabrica, valor = self._catalogo.buscar(codigo)
        self._cupons.append((codigo, fabrica, valor))

    def _mercadorias_com_descontos(self) -> Precificavel:
        precificavel: Precificavel = ValorMercadorias(self.subtotal())
        for _, fabrica, valor in self._cupons:
            precificavel = fabrica.aplicar(precificavel, valor)
        return precificavel

    # ---- totais
    def total(self) -> float:
        mercadorias = self._mercadorias_com_descontos().valor()
        return round(mercadorias + self.valor_frete(), 2)

    def resumo(self) -> str:
        linhas = ["=== Resumo do carrinho ==="]
        for item in self._itens:
            linhas.append(
                f"{item.quantidade}x {item.produto.nome:<10} {reais(item.subtotal()):>12}"
            )
        precificavel = self._mercadorias_com_descontos()
        linhas.append(f"Subtotal: {reais(self.subtotal())}")
        linhas.append(f"{precificavel.descricao()}: {reais(precificavel.valor())}")
        linhas.append(
            f"Frete ({self._estrategia_frete.nome}): {reais(self.valor_frete())}"
        )
        linhas.append(f"TOTAL: {reais(self.total())}")
        return "\n".join(linhas)
