import unittest

from src.texto import contar_palabras, slug, titulo, truncar


class TestSlug(unittest.TestCase):
    def test_slug_basico(self):
        self.assertEqual(slug("Hola Mundo"), "hola-mundo")

    def test_slug_acentos(self):
        self.assertTrue(slug("Canción Ñandú"))

    def test_slug_separadores_repetidos(self):
        self.assertEqual(slug("a  b"), "a-b")


class TestTitulo(unittest.TestCase):
    def test_titulo(self):
        self.assertEqual(titulo("hola mundo"), "Hola Mundo")

    def test_titulo_espacios(self):
        self.assertEqual(titulo("  varios   espacios "), "Varios Espacios")

    def test_titulo_conectores(self):
        self.assertEqual(titulo("el y la de"), "El y la de")


class TestTruncar(unittest.TestCase):
    def test_truncar_corto(self):
        self.assertEqual(truncar("abc", 5), "abc")

    def test_truncar_largo(self):
        self.assertEqual(truncar("abcdef", 4), "abc…")


class TestContarPalabras(unittest.TestCase):
    def test_contar_basico(self):
        self.assertEqual(contar_palabras("hola mundo"), 2)

    def test_contar_espacios_tabs_saltos(self):
        self.assertEqual(contar_palabras("  varios   espacios\tcon\ntabs "), 4)

    def test_contar_vacio(self):
        self.assertEqual(contar_palabras(""), 0)

    def test_contar_solo_espacios(self):
        self.assertEqual(contar_palabras("   "), 0)
