from dataclasses import dataclass


@dataclass(frozen=True)
class Produto:
    codigo: str
    nome: str
    preco: float
    peso_kg: float

    def rotulo(self) -> str:
        return f"{self.nome} ({self.codigo})"
