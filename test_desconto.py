import unittest

from desconto import calcular_desconto


class CalcularDescontoTest(unittest.TestCase):
    def test_aplica_percentual_sobre_o_preco(self):
        self.assertEqual(calcular_desconto(200, 10), 180)

    def test_zero_por_cento_mantem_o_preco(self):
        self.assertEqual(calcular_desconto(200, 0), 200)


if __name__ == "__main__":
    unittest.main()
