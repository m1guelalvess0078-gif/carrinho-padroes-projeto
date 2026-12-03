"""Cupons de desconto.

Padrão DECORATOR (estrutural): cada cupom "embrulha" outro Precificavel e
altera o valor devolvido, permitindo empilhar cupons em qualquer ordem.

Padrão FACTORY METHOD (criacional): cada FabricaCupom decide qual Decorator
concreto instanciar, sem que o Carrinho conheça as classes de cupom.
"""
from abc import ABC, abstractmethod

from loja.formatacao import reais


# ---------------------------------------------------------------- Decorator
class Precificavel(ABC):
    """Componente: qualquer coisa que possui um valor e uma descrição."""

    @abstractmethod
    def valor(self) -> float: ...

    @abstractmethod
    def descricao(self) -> str: ...


class ValorMercadorias(Precificavel):
    """Componente concreto: o subtotal dos itens, sem descontos."""

    def __init__(self, subtotal: float) -> None:
        self._subtotal = subtotal

    def valor(self) -> float:
        return round(self._subtotal, 2)

    def descricao(self) -> str:
        return "Mercadorias"


class CupomDecorator(Precificavel):
    """Decorator base: guarda o Precificavel interno e delega a ele."""

    def __init__(self, interno: Precificavel) -> None:
        self._interno = interno

    def valor(self) -> float:
        base = self._interno.valor()
        return round(max(0.0, base - self.desconto(base)), 2)

    def descricao(self) -> str:
        return f"{self._interno.descricao()} + {self.rotulo()}"

    @abstractmethod
    def desconto(self, base: float) -> float: ...

    @abstractmethod
    def rotulo(self) -> str: ...


class CupomPercentual(CupomDecorator):
    def __init__(self, interno: Precificavel, percentual: float) -> None:
        super().__init__(interno)
        self._percentual = percentual

    def desconto(self, base: float) -> float:
        return base * self._percentual / 100

    def rotulo(self) -> str:
        return f"cupom -{self._percentual:g}%"


class CupomValorFixo(CupomDecorator):
    def __init__(self, interno: Precificavel, valor_desconto: float) -> None:
        super().__init__(interno)
        self._valor_desconto = valor_desconto

    def desconto(self, base: float) -> float:
        return min(self._valor_desconto, base)

    def rotulo(self) -> str:
        return f"cupom -{reais(self._valor_desconto)}"


# ------------------------------------------------------------ Factory Method
class FabricaCupom(ABC):
    """Creator: define a operação comum (aplicar) e deixa a criação do
    Decorator concreto para as subclasses (factory method)."""

    def aplicar(self, base: Precificavel, valor: float) -> Precificavel:
        if valor <= 0:
            raise ValueError("O valor do cupom deve ser positivo.")
        return self.criar_cupom(base, valor)

    @abstractmethod
    def criar_cupom(self, base: Precificavel, valor: float) -> CupomDecorator:
        """Factory method: cada subclasse instancia o cupom adequado."""


class FabricaCupomPercentual(FabricaCupom):
    def criar_cupom(self, base: Precificavel, valor: float) -> CupomDecorator:
        if valor > 100:
            raise ValueError("Cupom percentual não pode passar de 100%.")
        return CupomPercentual(base, valor)


class FabricaCupomValorFixo(FabricaCupom):
    def criar_cupom(self, base: Precificavel, valor: float) -> CupomDecorator:
        return CupomValorFixo(base, valor)


class CatalogoCupons:
    """Associa o código digitado pelo cliente à fábrica e ao valor do cupom."""

    def __init__(self) -> None:
        self._cupons: dict[str, tuple[FabricaCupom, float]] = {
            "PROMO10": (FabricaCupomPercentual(), 10.0),
            "MENOS20": (FabricaCupomValorFixo(), 20.0),
        }

    def buscar(self, codigo: str) -> tuple[FabricaCupom, float]:
        try:
            return self._cupons[codigo.strip().upper()]
        except KeyError:
            raise ValueError(f"Cupom inválido: {codigo}") from None
