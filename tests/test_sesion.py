import unittest

from src.auth.sesion import es_valida, expira_en


class TestSesion(unittest.TestCase):
    def test_expira_en(self):
        self.assertEqual(expira_en(1000), 1000 + 1800)

    def test_vigente_justo_antes(self):
        self.assertTrue(es_valida(1000, 1000 + 1799))

    def test_caducada_en_el_limite(self):
        self.assertFalse(es_valida(1000, 1000 + 1800))
