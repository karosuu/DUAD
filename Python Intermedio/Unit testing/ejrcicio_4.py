import unittest


# Función del ejercicio 4
def string_revert(my_string):
    reverted_string = ""

    for i in range(len(my_string) - 1, -1, -1):
        reverted_string += my_string[i]

    return reverted_string


# Pruebas del ejercicio 4
class TestReversal(unittest.TestCase):
    # Comprueba que la frase del ejemplo se invierta correctamente.
    def test_reverse_example_sentence(self):
        self.assertEqual(string_revert("Hola mundo"), "odnum aloH")

    # Comprueba que una palabra se invierta correctamente.
    def test_reverse_word(self):
        self.assertEqual(string_revert("Python"), "nohtyP")

    # Comprueba que una cadena vacía devuelva otra cadena vacía.
    def test_reverse_empty_string(self):
        self.assertEqual(string_revert(""), "")


if __name__ == "__main__":
    unittest.main()