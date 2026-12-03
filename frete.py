"""Padrão STRATEGY (comportamental): cada forma de entrega é uma estratégia
intercambiável. O Carrinho depende apenas da abstração EstrategiaFrete."""
from abc import ABC, abstractmethod


class EstrategiaFrete(ABC):
    """Contrato comum: todo cálculo de frete expõe calcular()."""

    nome: str = "Frete"

    @abstractmethod
    def calcular(self, peso_total_kg: float) -> float:
        """Retorna o valor do frete, em reais, para o peso informado."""


class FretePAC(EstrategiaFrete):
    nome = "PAC"

    def __init__(self, valor_base: float = 12.0, valor_por_kg: float = 4.0) -> None:
        self._valor_base = valor_base
        self._valor_por_kg = valor_por_kg

    def calcular(self, peso_total_kg: float) -> float:
        return round(self._valor_base + self._valor_por_kg * peso_total_kg, 2)


class FreteSedex(EstrategiaFrete):
    nome = "SEDEX"

    def __init__(self, valor_base: float = 25.0, valor_por_kg: float = 8.0) -> None:
        self._valor_base = valor_base
        self._valor_por_kg = valor_por_kg

    def calcular(self, peso_total_kg: float) -> float:
        return round(self._valor_base + self._valor_por_kg * peso_total_kg, 2)


class RetiradaNaLoja(EstrategiaFrete):
    nome = "Retirada na loja"

    def calcular(self, peso_total_kg: float) -> float:
        return 0.0
