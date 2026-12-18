class Inventario:
    """ Administra la colecion de productos registrados """

    def __init__(self):
        self.productos = {}

    def registrar_producto(self, producto):
        if producto.codigo in self.productos:
            raise ValueError("El producto ya esta registrado")
        self.productos[producto.codigo]= producto

    def buscar_por_codigo(self, codigo):
        return self.productos.get(str(codigo).strip().upper())

    def listar_productos(self):
        """Lista todos los productos registrados en el inventario"""
        return list(self.productos.values())

    def calcular_valor_total(self):
        """Calcula el valor total de todos los productos en inventario"""
        return sum(producto.calcular_valor() for producto in self.productos.values())