import unittest

from loja.carrinho import Carrinho
from loja.frete import EstrategiaFrete, FretePAC, FreteSedex, RetiradaNaLoja
from loja.produto import Produto

TECLADO = Produto("P001", "Teclado", 150.00, 0.6)
MOUSE = Produto("P002", "Mouse", 80.00, 0.2)


def carrinho_padrao() -> Carrinho:
    c = Carrinho()
    c.adicionar(TECLADO, 1)
    c.adicionar(MOUSE, 2)  # subtotal 310.00, peso 1.0 kg
    return c


class TesteFrete(unittest.TestCase):
    def test_estrategias(self):
        self.assertEqual(FretePAC().calcular(1.0), 16.00)
        self.assertEqual(FreteSedex().calcular(1.0), 33.00)
        self.assertEqual(RetiradaNaLoja().calcular(1.0), 0.0)

    def test_troca_de_estrategia_em_tempo_de_execucao(self):
        c = carrinho_padrao()
        c.definir_frete(FretePAC())
        self.assertEqual(c.total(), 326.00)
        c.definir_frete(FreteSedex())
        self.assertEqual(c.total(), 343.00)

    def test_nova_estrategia_sem_alterar_carrinho(self):
        class FreteFixo(EstrategiaFrete):
            nome = "Fixo"

            def calcular(self, peso_total_kg: float) -> float:
                return 9.90

        c = carrinho_padrao()
        c.definir_frete(FreteFixo())
        self.assertEqual(c.total(), 319.90)

    def test_carrinho_vazio_nao_cobra_frete(self):
        c = Carrinho()
        c.definir_frete(FreteSedex())
        self.assertEqual(c.total(), 0.0)


class TesteCupons(unittest.TestCase):
    def test_percentual(self):
        c = carrinho_padrao()
        c.aplicar_cupom("PROMO10")
        self.assertEqual(c.total(), 279.00)

    def test_valor_fixo(self):
        c = carrinho_padrao()
        c.aplicar_cupom("MENOS20")
        self.assertEqual(c.total(), 290.00)

    def test_cupons_empilhados_mais_frete(self):
        c = carrinho_padrao()
        c.definir_frete(FretePAC())
        c.aplicar_cupom("PROMO10")
        c.aplicar_cupom("MENOS20")
        self.assertEqual(c.total(), 275.00)  # 310 -> 279 -> 259 + 16

    def test_desconto_nunca_deixa_total_negativo(self):
        c = Carrinho()
        c.adicionar(Produto("P003", "Caneta", 5.00, 0.01))
        c.aplicar_cupom("MENOS20")
        self.assertEqual(c.total(), 0.0)

    def test_cupom_invalido_e_repetido(self):
        c = carrinho_padrao()
        with self.assertRaises(ValueError):
            c.aplicar_cupom("NAOEXISTE")
        c.aplicar_cupom("PROMO10")
        with self.assertRaises(ValueError):
            c.aplicar_cupom("promo10")


if __name__ == "__main__":
    unittest.main()
