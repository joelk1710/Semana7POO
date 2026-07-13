from dataclasses import dataclass

@dataclass
class Cliente:
    nombre: str
    correo: str
    id_cliente: str

    def mostrar_informacion(self) -> str:
        return f"ID: {self.id_cliente} | Cliente: {self.nombre} | Correo: {self.correo}"