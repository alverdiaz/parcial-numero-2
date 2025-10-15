class Cliente:
    def __init__(self, nombre, correo):
        self.nombre = nombre
        self.correo = correo


class ValidadorEmail:
    def validar(self, correo):
        return "@" in correo and "." in correo


class RepositorioCliente:
    def __init__(self):
        self.clientes = []

    def agregar(self, cliente):
        self.clientes.append(cliente)

    def obtener_todos(self):
        return self.clientes


class ServicioCliente:
    def __init__(self, validador, repositorio):
        self.validador = validador
        self.repositorio = repositorio

    def registrar_cliente(self, nombre, correo):
        if not self.validador.validar(correo):
            raise ValueError("Correo inválido")
        cliente = Cliente(nombre, correo)
        self.repositorio.agregar(cliente)
        return cliente
