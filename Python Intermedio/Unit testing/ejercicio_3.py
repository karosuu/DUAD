import unittest


# Función del ejercicio 3
def numbers_addition(numbered_list):
    total_sum = 0
    for number in numbered_list:
        total_sum += number
    return total_sum


# Pruebas del ejercicio 3
class TestAddition(unittest.TestCase):
    # Comprueba la lista del ejemplo.
    def test_example_list(self):
        self.assertEqual(numbers_addition([4, 6, 2, 29]), 41)

    # Comprueba una lista con un número negativo.
    def test_list_with_negative_number(self):
        self.assertEqual(numbers_addition([10, -3, 5]), 12)

    # Comprueba una lista con un solo número.
    def test_list_with_one_number(self):
        self.assertEqual(numbers_addition([7]), 7)


if __name__ == "__main__":
    unittest.main()