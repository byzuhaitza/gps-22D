import unittest
import transform

"""Tests unitarios del proyecto."""

class TestStringMethods(unittest.TestCase):
    """Pruebas de la clase StringMethods"""
    def test_is_upper(self):
            """Prueba convertir a mayusculas"""
        sting = transform.to_upper_case("hello")
        self.assertEqual(sting, "HELLO")

    def test_is_lower(self):
            """Prueba convertir a minusculas"""
        sting = transform.to_lower_case("HELLO")
        self.assertEqual(sting, "hello")

    def test_is_capitalize(self):
            """Prueba convertir a palabra capitalizada"""
        sting = transform.to_capitalize("HELLO")
        self.assertEqual(sting, "Hello")


if __name__ == '__main__':
    unittest.main()
