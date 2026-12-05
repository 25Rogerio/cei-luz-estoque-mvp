import unittest


def validar_baixa(saldo_atual, quantidade):
    if quantidade <= 0:
        raise ValueError("Quantidade deve ser maior que zero.")
    if quantidade > saldo_atual:
        raise ValueError("Saldo insuficiente para a baixa.")
    return saldo_atual - quantidade


class TestEstoqueCeiLuz(unittest.TestCase):
    def test_baixa_valida(self):
        self.assertEqual(validar_baixa(10, 4), 6)

    def test_bloqueio_saldo_negativo(self):
        with self.assertRaises(ValueError):
            validar_baixa(3, 5)


if __name__ == "__main__":
    unittest.main()
