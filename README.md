# Módulo de Carrinho de Compras — UML e Padrões de Projeto

Prova de concepção (console, Python 3.10+) do trabalho integrador das Aulas 9 a 15.

| Padrão | Categoria | Onde |
|---|---|---|
| **Strategy** (implementação principal) | Comportamental | `loja/frete.py` + `Carrinho.definir_frete` |
| Decorator | Estrutural | `loja/cupons.py` (`CupomDecorator`) |
| Factory Method | Criacional | `loja/cupons.py` (`FabricaCupom`) |

## Como executar

```bash
python main.py                 # demonstração em console
python -m unittest -v          # testes automatizados
```

## Estrutura

```
loja/
  produto.py      # Produto
  frete.py        # Strategy: EstrategiaFrete, FretePAC, FreteSedex, RetiradaNaLoja
  cupons.py       # Decorator + Factory Method + CatalogoCupons
  carrinho.py     # Carrinho (Context) e ItemCarrinho
  formatacao.py   # formatação de valores em reais
tests/test_carrinho.py
main.py
```
