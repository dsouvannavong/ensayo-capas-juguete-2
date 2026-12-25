import unittest

from src.texto import slug, titulo, truncar


class TestSlug(unittest.TestCase):
    def test_slug_basico(self):
        self.assertEqual(slug("Hola Mundo"), "hola-mundo")

    def test_slug_acentos(self):
        self.assertEqual(slug("Canción Ñandú"), "cancion-nandu")


class TestTitulo(unittest.TestCase):
    def test_titulo(self):
        self.assertEqual(titulo("hola mundo"), "Hola Mundo")

    def test_titulo_espacios(self):
        self.assertEqual(titulo("  varios   espacios "), "Varios Espacios")


class TestTruncar(unittest.TestCase):
    def test_truncar_corto(self):
        self.assertEqual(truncar("abc", 5), "abc")

    def test_truncar_largo(self):
        self.assertEqual(truncar("abcdef", 4), "abc…")
