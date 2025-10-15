import unittest
import sys, os

# Agregar la ruta del directorio padre para que Python encuentre el paquete src
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.Clientes import Cliente, ValidadorEmail, RepositorioCliente, ServicioCliente


class TestServicioCliente(unittest.TestCase):
    def setUp(self):
        self.validador = ValidadorEmail()
        self.repositorio = RepositorioCliente()
        self.servicio = ServicioCliente(self.validador, self.repositorio)

    def test_registro_cliente_valido(self):
        cliente = self.servicio.registrar_cliente("Juan Pérez", "juan@gmail.com")
        self.assertEqual(cliente.nombre, "Juan Pérez")
        self.assertIn(cliente, self.repositorio.obtener_todos())

    def test_registro_cliente_invalido(self):
        with self.assertRaises(ValueError):
            self.servicio.registrar_cliente("Ana", "correo-invalido")

    def test_validador_email(self):
        self.assertTrue(self.validador.validar("user@test.com"))
        self.assertFalse(self.validador.validar("usertest.com"))


if __name__ == "__main__":
    unittest.main()
