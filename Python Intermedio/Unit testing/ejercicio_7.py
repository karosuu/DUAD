import unittest


# Función del ejercicio 7
def prime_number(number):
    if number <= 1:
        return False

    for i in range(2, number):
        if number % i == 0:
            return False

    return True


# Pruebas del ejercicio 7
class TestPrimeNumber(unittest.TestCase):
    # Comprueba que 2 se reconozca como primo.
    def test_two_is_prime(self):
        self.assertTrue(prime_number(2))

    # Comprueba que 4 se reconozca como no primo.
    def test_four_is_not_prime(self):
        self.assertFalse(prime_number(4))

    # Comprueba que 13 se reconozca como primo.
    def test_thirteen_is_prime(self):
        self.assertTrue(prime_number(13))


if __name__ == "__main__":
    unittest.main()