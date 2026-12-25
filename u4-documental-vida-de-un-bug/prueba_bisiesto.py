"""Pruebas unitarias de es_bisiesto: el depredador natural del bug.

Córrelas con:
    python -m unittest -v prueba_bisiesto

unittest y calendar vienen con Python: no hay nada que instalar.
Los métodos empiezan con «test» porque así los encuentra unittest.
"""
import calendar
import unittest

from bisiesto import es_bisiesto


class PruebaBisiesto(unittest.TestCase):
    def test_anio_comun(self):
        self.assertFalse(es_bisiesto(2025))

    def test_cada_cuatro_anios(self):
        self.assertTrue(es_bisiesto(2024))

    def test_siglo_no_bisiesto(self):
        self.assertFalse(es_bisiesto(1900))

    def test_cada_cuatrocientos(self):
        self.assertTrue(es_bisiesto(2000))

    def test_igual_que_python(self):
        # calendar.isleap usa el calendario gregoriano; comparamos cuatro siglos.
        for anio in range(1600, 2401):
            with self.subTest(anio=anio):
                self.assertEqual(es_bisiesto(anio), calendar.isleap(anio))


if __name__ == "__main__":
    unittest.main()
