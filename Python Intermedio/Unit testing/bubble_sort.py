
import unittest


# Bubble sort es un algoritmo de ordenamiento que funciona 
# comparando elementos adyacentes y cambiándolos de posición 
# si están en el orden incorrecto. Este proceso se repite 
# hasta que no se necesiten más cambios, lo que significa 
# que la lista está ordenada.

def bubble_sort(list_to_sort):

    # Validamos que el parámetro recibido sea una lista
    if not isinstance(list_to_sort, list):
        raise TypeError("El parámetro debe ser una lista")

    # Repetimos la iteración de la lista por todos los elementos para moverlos al final
    for outer_index in range(0, len(list_to_sort) - 1):

        # Usamos esta variable para revisar si hemos movido elementos
        has_made_changes = False

        # Le restamos uno al length para parar en el penúltimo elemento
        # Usamos el índice exterior para restar las ejecuciones de
        # los elementos que ya están ordenados al final
        for index in range(0, len(list_to_sort) - 1 - outer_index):

            # Guardamos los valores del elemento actual y el siguiente
            current_element = list_to_sort[index]
            next_element = list_to_sort[index + 1]

            print(
                f"-- Iteración {outer_index}, {index}. Elemento actual: {current_element}, Siguiente elemento: {next_element}"
            )

            # Si el actual es mayor al siguiente, intercambiamos 
            # sus posiciones
            if current_element > next_element:
                print("El elemento actual es mayor al siguiente. Intercambiándolos...")
                list_to_sort[index] = next_element
                list_to_sort[index + 1] = current_element
                has_made_changes = True

        # Si no hemos movido elementos, la lista ya está ordenada
        if not has_made_changes:
            return


# UNIT TESTS
class TestBubbleSort(unittest.TestCase):

    # Test 1: Funciona con una lista pequeña
    def test_small_list(self):
        my_list = [5, 3, 8, 1]
        expected_list = [1, 3, 5, 8]

        bubble_sort(my_list)

        self.assertEqual(my_list, expected_list)

    # Test 2: Funciona con una lista grande (más de 100 elementos)
    def test_large_list(self):
        my_list = list(range(150, 0, -1))
        expected_list = list(range(1, 151))

        bubble_sort(my_list)

        self.assertEqual(my_list, expected_list)

    # Test 3: Funciona con una lista vacía
    def test_empty_list(self):
        my_list = []
        expected_list = []

        bubble_sort(my_list)

        self.assertEqual(my_list, expected_list)

    # Test 4: No funciona con parámetros que no sean una lista
    def test_invalid_parameter(self):
        with self.assertRaises(TypeError):
            bubble_sort("hola")


if __name__ == "__main__":
    unittest.main()
