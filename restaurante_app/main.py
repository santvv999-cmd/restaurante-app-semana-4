from modelos.producto import Producto
from modelos.cliente import Cliente
from modelos.pedido import Pedido
from servicios.restaurante import Restaurante


# Crear restaurante
restaurante = Restaurante("Sabores del Ecuador")


# Función para validar números enteros
def solicitar_numero(mensaje, minimo, maximo):
    while True:
        try:
            numero = int(input(mensaje))

            if minimo <= numero <= maximo:
                return numero
            else:
                print("Seleccione una opción válida.")

        except ValueError:
            print("Debe ingresar un número.")


# Registrar productos disponibles
producto1 = Producto("Hamburguesa", 3.50, "Comida rápida")
producto2 = Producto("Pizza", 4.00, "Comida italiana")
producto3 = Producto("Jugo natural", 1.50, "Bebidas")
producto4 = Producto("Salchipapa", 3.00, "Comida rápida")
producto5 = Producto("Ensalada", 2.50, "Comida saludable")

restaurante.agregar_producto(producto1)
restaurante.agregar_producto(producto2)
restaurante.agregar_producto(producto3)
restaurante.agregar_producto(producto4)
restaurante.agregar_producto(producto5)


# REGISTRO DE CLIENTES
print("\n================================")
print("       REGISTRO DE CLIENTES")
print("================================")

while True:
    nombre = input("\nNombre del cliente: ").strip()
    cedula = input("Cédula: ").strip()
    telefono = input("Teléfono: ").strip()

    if not nombre or not cedula or not telefono:
        print("Todos los campos son obligatorios.")
        continue

    cliente = Cliente(nombre, cedula, telefono)
    restaurante.agregar_cliente(cliente)

    print("Cliente registrado correctamente.")

    continuar = input(
        "¿Desea registrar otro cliente? (s/n): "
    ).lower().strip()

    if continuar != "s":
        break


# REGISTRO DE PEDIDOS
print("\n================================")
print("        REGISTRO DE PEDIDOS")
print("================================")

numero_pedido = 1

while True:

    if not restaurante.clientes:
        print("No existen clientes registrados.")
        break

    # Mostrar clientes
    print("\nCLIENTES REGISTRADOS:")

    for i, cliente in enumerate(restaurante.clientes, start=1):
        print(f"{i}. {cliente.nombre}")

    opcion_cliente = solicitar_numero(
        "Seleccione el cliente: ",
        1,
        len(restaurante.clientes)
    )

    cliente_seleccionado = restaurante.clientes[
        opcion_cliente - 1
    ]

    # Mostrar productos
    print("\nPRODUCTOS DISPONIBLES:")

    for i, producto in enumerate(restaurante.productos, start=1):
        print(
            f"{i}. {producto.nombre} "
            f"- ${producto.precio:.2f}"
        )

    # Seleccionar productos
    productos_pedido = []

    while True:
        opcion_producto = solicitar_numero(
            "Seleccione el producto: ",
            1,
            len(restaurante.productos)
        )

        producto_seleccionado = restaurante.productos[
            opcion_producto - 1
        ]

        productos_pedido.append(producto_seleccionado)

        otro = input(
            "¿Desea agregar otro producto? (s/n): "
        ).lower().strip()

        if otro != "s":
            break

    # Crear pedido
    pedido = Pedido(
        numero_pedido,
        cliente_seleccionado,
        productos_pedido
    )

    restaurante.agregar_pedido(pedido)

    print("\nPedido registrado correctamente.")
    print(pedido)

    numero_pedido += 1

    continuar = input(
        "\n¿Desea registrar otro pedido? (s/n): "
    ).lower().strip()

    if continuar != "s":
        break


# MOSTRAR INFORMACIÓN FINAL
print("\n================================")
print("       SISTEMA RESTAURANTE")
print("================================")

restaurante.mostrar_productos()
restaurante.mostrar_clientes()
restaurante.mostrar_pedidos()
restaurante.mostrar_resumen()

print("\nPrograma finalizado.")