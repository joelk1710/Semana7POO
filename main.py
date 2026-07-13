from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

def menu_principal():
    servicio_restaurante = Restaurante()

    while True:
        print("\n" + "="*40)
        print("        SISTEMA DE RESTAURANTE")
        print("="*40)
        print("1. Registrar producto")
        print("2. Listar productos")
        print("3. Buscar producto")
        print("-" * 40)
        print("4. Registrar cliente")
        print("5. Listar clientes")
        print("6. Buscar cliente")
        print("-" * 40)
        print("7. Salir")
        
        opcion = input("Seleccione una opción (1-7): ").strip()

        if opcion == "1":
            print("\n--- REGISTRAR NUEVO PRODUCTO ---")
            try:
                nombre = input("Nombre del producto: ")
                categoria = input("Categoría: ")
                precio = float(input("Precio (ej. 4.50): "))
                
                nuevo_producto = Producto(nombre, categoria, precio)
                servicio_restaurante.registrar_producto(nuevo_producto)
                print("¡Producto registrado con éxito!")
            except ValueError as error:
                print(f"Error de validación: {error}")
            except Exception:
                print("Ocurrió un error. Verifique que el precio sea un número válido.")

        elif opcion == "2":
            print("\n--- LISTA DE PRODUCTOS ---")
            productos = servicio_restaurante.obtener_productos()
            if not productos:
                print("No hay productos registrados en el sistema.")
            else:
                for producto in productos:
                    print(producto.mostrar_informacion())

        elif opcion == "3":
            print("\n--- BUSCAR PRODUCTO ---")
            nombre_buscar = input("Ingrese el nombre del producto a buscar: ")
            resultados = servicio_restaurante.buscar_producto_por_nombre(nombre_buscar)
            if not resultados:
                print("No se encontraron coincidencias para la búsqueda.")
            else:
                print(f"\nResultados encontrados ({len(resultados)}):")
                for producto in resultados:
                    print(producto.mostrar_informacion())

        elif opcion == "4":
            print("\n--- REGISTRAR NUEVO CLIENTE ---")
            id_cliente = input("Identificador único (Cédula/RUC/ID): ").strip()
            
            if servicio_restaurante.buscar_cliente_por_id(id_cliente) is not None:
                print("Error: Ya existe un cliente registrado con ese identificador.")
                continue

            nombre = input("Nombre del cliente: ").strip()
            correo = input("Correo electrónico: ").strip()

            if not id_cliente or not nombre or not correo:
                print("Error: Todos los campos del cliente son obligatorios.")
                continue

            nuevo_cliente = Cliente(nombre, correo, id_cliente)
            servicio_restaurante.registrar_cliente(nuevo_cliente)
            print("¡Cliente registrado con éxito!")

        elif opcion == "5":
            print("\n--- LISTA DE CLIENTES ---")
            clientes = servicio_restaurante.obtener_clientes()
            if not clientes:
                print("No hay clientes registrados en el sistema.")
            else:
                for cliente in clientes:
                    print(cliente.mostrar_informacion())

        elif opcion == "6":
            print("\n--- BUSCAR CLIENTE ---")
            id_buscar = input("Ingrese el identificador (ID) del cliente: ")
            cliente = servicio_restaurante.buscar_cliente_por_id(id_buscar)
            if cliente is None:
                print("No se encontró ningún cliente con ese identificador.")
            else:
                print("\nCliente encontrado:")
                print(cliente.mostrar_informacion())

        elif opcion == "7":
            print("\nGracias por utilizar el Sistema de Restaurante. ¡Hasta pronto!")
            break
        else:
            print("Opción inválida. Intente de nuevo seleccionando un número del 1 al 7.")

if __name__ == "__main__":
    menu_principal()