class Restaurante:
    def __init__(self, nombre):
        self.nombre = nombre
        self.productos = []
        self.clientes = []
        self.pedidos = []

    # Agregar productos
    def agregar_producto(self, producto):
        self.productos.append(producto)

    # Agregar clientes
    def agregar_cliente(self, cliente):
        self.clientes.append(cliente)

    # Agregar pedidos
    def agregar_pedido(self, pedido):
        self.pedidos.append(pedido)

    # Mostrar productos
    def mostrar_productos(self):
        print("\n===== PRODUCTOS =====")
        for producto in self.productos:
            print(producto)

    # Mostrar clientes
    def mostrar_clientes(self):
        print("\n===== CLIENTES =====")
        for cliente in self.clientes:
            print(cliente)

    # Mostrar pedidos
    def mostrar_pedidos(self):
        print("\n===== PEDIDOS =====")
        for pedido in self.pedidos:
            print(pedido)

    # Mostrar resumen
    def mostrar_resumen(self):
        print("\n===== RESUMEN DEL RESTAURANTE =====")
        print("Restaurante:", self.nombre)
        print("Total de productos:", len(self.productos))
        print("Total de clientes:", len(self.clientes))
        print("Total de pedidos:", len(self.pedidos))
