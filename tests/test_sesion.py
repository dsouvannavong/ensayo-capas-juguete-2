import unittest

from src.auth.sesion import es_valida, expira_en, segundos_restantes


class TestSesion(unittest.TestCase):
    def test_expira_en(self):
        self.assertEqual(expira_en(1000), 1000 + 1800)

    def test_vigente_justo_antes(self):
        self.assertTrue(es_valida(1000, 1000 + 1799))

    def test_caducada_en_el_limite(self):
        self.assertFalse(es_valida(1000, 1000 + 1800))


class TestSegundosRestantes(unittest.TestCase):
    def test_recien_emitida(self):
        self.assertEqual(segundos_restantes(1000, 1000), 1800)

    def test_un_segundo_antes(self):
        self.assertEqual(segundos_restantes(1000, 2799), 1)

    def test_en_el_limite(self):
        self.assertEqual(segundos_restantes(1000, 2800), 0)

    def test_caducada_nunca_negativo(self):
        self.assertEqual(segundos_restantes(1000, 6000), 0)
