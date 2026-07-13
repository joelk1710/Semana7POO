from modelos.producto import Producto
from modelos.cliente import Cliente

class Restaurante:
    def __init__(self):
        self.__lista_productos: list[Producto] = []
        self.__lista_clientes: list[Cliente] = []

    def registrar_producto(self, producto: Producto):
        self.__lista_productos.append(producto)

    def obtener_productos(self) -> list[Producto]:
        return self.__lista_productos

    def buscar_producto_por_nombre(self, nombre: str) -> list[Producto]:
        nombre_buscado = name = nombre.strip().lower()
        return [p for p in self.__lista_productos if nombre_buscado in p.nombre.lower()]

    def registrar_cliente(self, cliente: Cliente):
        self.__lista_clientes.append(cliente)

    def obtener_clientes(self) -> list[Cliente]:
        return self.__lista_clientes

    def buscar_cliente_por_id(self, id_cliente: str) -> Cliente | None:
        id_buscado = id_cliente.strip()
        for cliente in self.__lista_clientes:
            if cliente.id_cliente == id_buscado:
                return cliente
        return None