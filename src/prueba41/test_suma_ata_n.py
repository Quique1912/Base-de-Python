import unittest
from suma_ata_n import suma_ata_n


class TestSumaAtaN(unittest.TestCase):
    def test_valores_normais(self):
        self.assertEqual(suma_ata_n(1), 1)     # 1
        self.assertEqual(suma_ata_n(3), 6)     # 1+2+3 = 6
        self.assertEqual(suma_ata_n(5), 15)    # 1+2+3+4+5 = 15
        self.assertEqual(suma_ata_n(10), 55)   # 1+2+...+10 = 55

    def test_cero(self):
        self.assertEqual(suma_ata_n(0), 0)     # A suma ata 0 é 0

    def test_negativo(self):
        with self.assertRaises(ValueError):
            suma_ata_n(-5)


if __name__ == "__main__":
    unittest.main()
