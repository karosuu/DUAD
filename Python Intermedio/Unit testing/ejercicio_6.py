import unittest


# Función del ejercicio 6
def alphabetic_order(text):
    words = text.split("-")
    words.sort()

    return "-".join(words)


# Pruebas del ejercicio 6
class TestWordOrder(unittest.TestCase):
    # Comprueba el resultado del ejemplo del ejercicio.
    def test_example_string(self):
        value = "python-variable-funcion-computadora-monitor"
        expected = "computadora-funcion-monitor-python-variable"
        self.assertEqual(alphabetic_order(value), expected)

    # Comprueba que las palabras desordenadas queden ordenadas.
    def test_words_in_reverse_order(self):
        self.assertEqual(alphabetic_order("z-a-m"), "a-m-z")

    # Comprueba que una sola palabra se mantenga igual.
    def test_single_word(self):
        self.assertEqual(alphabetic_order("solo"), "solo")


if __name__ == "__main__":
    unittest.main()