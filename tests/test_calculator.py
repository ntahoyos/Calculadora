import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from calculator_core import calcular, mostrar_numero


class PruebasCalculadora(unittest.TestCase):
    def test_operaciones_basicas(self):
        self.assertEqual(calcular("8+2"), 10)
        self.assertEqual(calcular("9-4"), 5)
        self.assertEqual(calcular("6×7"), 42)
        self.assertEqual(calcular("20÷4"), 5)

    def test_parentesis_y_decimales(self):
        self.assertEqual(calcular("(2+3)*4"), 20)
        self.assertEqual(calcular("1.5+2.25"), 3.75)

    def test_porcentaje(self):
        self.assertEqual(calcular("25%*200"), 50)

    def test_division_por_cero(self):
        with self.assertRaises(ZeroDivisionError):
            calcular("5/0")

    def test_rechaza_codigo(self):
        with self.assertRaises(ValueError):
            calcular("__import__('os').system('echo peligro')")

    def test_formato(self):
        self.assertEqual(mostrar_numero(12.0), "12")
        self.assertEqual(mostrar_numero(2.5), "2.5")


if __name__ == "__main__":
    unittest.main()
