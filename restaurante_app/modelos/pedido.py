class Pedido:
    def __init__(self, numero, cliente, productos):
        self.numero = numero
        self.cliente = cliente
        self.productos = productos

    def calcular_total(self):
        total = 0

        for producto in self.productos:
            total += producto.precio

        return total

    def __str__(self):
        detalle = ", ".join(
            producto.nombre for producto in self.productos
        )

        return (
            f"Pedido N°: {self.numero} | "
            f"Cliente: {self.cliente.nombre} | "
            f"Productos: {detalle} | "
            f"Total: ${self.calcular_total():.2f}"
        )