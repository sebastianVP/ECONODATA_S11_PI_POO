class Producto:
    """Representa un producto y administra sus datos y existencia"""

    def __init__(self,codigo,nombre,precio,stock):
        codigo = str(codigo).strip().upper()
        nombre = str(nombre).strip()

        if not codigo:
            raise ValueError("El codigo no puede estar vacio")
        if not nombre:
            raise ValueError("El nombre no puede estar vacio")
        if precio <0:
            raise ValueError("El precio no puede ser negativo")
        if stock <0:
            raise ValueError("El stock no puede ser negativo")
        self.codigo = codigo
        self.nombre = nombre
        self.precio = float(precio)
        self.stock = int(stock)

    def calcular_valor(self):
        """Calcula el valor total del producto en inventario"""
        return self.precio * self.stock

    def actualizar_stock(self, cantidad):
        """Actualiza el stock del producto sumando la cantidad indicada"""
        nuevo_stock = self.stock + cantidad
        if nuevo_stock < 0:
            raise ValueError("No se puede actualizar el stock a un valor negativo")
        self.stock = nuevo_stock

    def mostrar_informacion(self):
        """Muestra la información del producto"""
        print(f"Codigo: {self.codigo}")
        print(f"Producto: {self.nombre}")
        print(f"Precio: {self.precio}")
        print (f"Stock: {self.stock}")
        print (f"Valor en inventario:S/. {self.calcular_valor()}")
