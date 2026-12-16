import unittest


# Función del ejercicio 5
def detect_letters(letters):
    upper_count = 0
    lower_count = 0

    for letter in letters:
        if letter.isupper():
            upper_count += 1
        elif letter.islower():
            lower_count += 1

    return {"Mayusculas": upper_count, "minusculas": lower_count}


# Pruebas del ejercicio 5
class TestLetterCounter(unittest.TestCase):
    # Comprueba los conteos del ejemplo del ejercicio.
    def test_example_sentence(self):
        expected = {"Mayusculas": 3, "minusculas": 13}
        self.assertEqual(detect_letters("I love Nación Sushi"), expected)

    # Comprueba una cadena con tres mayúsculas y tres minúsculas.
    def test_uppercase_and_lowercase_letters(self):
        expected = {"Mayusculas": 3, "minusculas": 3}
        self.assertEqual(detect_letters("ABC xyz"), expected)

    # Comprueba que los números y signos no se cuenten como letras.
    def test_ignore_numbers_and_symbols(self):
        expected = {"Mayusculas": 1, "minusculas": 1}
        self.assertEqual(detect_letters("42!? Áb"), expected)


if __name__ == "__main__":
    unittest.main()