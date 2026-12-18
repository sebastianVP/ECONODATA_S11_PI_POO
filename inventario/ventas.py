class Venta:
    """Representa una venta que contiene productos y cantidades"""

    def __init__(self, cliente):
        cliente = str(cliente).strip()
        if not cliente:
            raise ValueError("El cliente es obligatorio")

        self.cliente= cliente
        # Cada detalle contiene una referencia a un objeto Prducto y una cantidad
        self.detalles =[]
        self.confirmada = False

    def agregar_producto(self, producto, cantidad):
        if self.confirmada:
            raise ValueError("No se puede modificar una venta confirmada")
        if not isinstance(cantidad,int) or cantidad <=0:
            raise ValueError("La canidad debe ser un entero mayor que cero")

        # Consideremos tambie las unidades ya agregadas de este mismo producto.
        cantidad_existente = sum(unidades for item, unidades in self.detalles if item.codigo == producto.codigo)
        if cantidad_existente +cantidad > producto.stock:
            raise ValueError("La cantidad solicitada super el stock disponible")
        self.detalles.append((producto,cantidad))

    def calcular_total(self):
        return sum(producto.precio*cantidad for producto, cantidad in self.detalles)

    def confirmar(self):
        if self.confirmada:
            raise ValueError("La venta ya fue cnfirmada")
        if not self.detalles:
            raise ValueError("No se pude confirmar una venta vacia.")
        # Verificamos nuevamente antes de descontar existencia
        cantidades ={}
        productos = {}


        for producto, cantidad in self.detalles:
            cantidades[producto.codigo]= cantidades.get(producto.codigo,0)+ cantidad
            productos[producto.codigo]= producto

        for codigo,cantidad in cantidades.items():
            if productos[codigo].stock < cantidad:
                raise ValueError(f"stock insuficiente para {producto[codigo].nombre}")

        for codigo , cantidad in cantidades.items():
            productos[codigo].actualizar_stock(-cantidad)

        self.confirmada = True
    
    def mostrar_resumen(self):
        print("=" * 58)
        print("                    RESUMEN DE VENTA")
        print("=" * 58)
        print(f"Cliente: {self.cliente}")
        for producto, cantidad in self.detalles:
            subtotal = producto.precio * cantidad
            print(
                f"{producto.nombre:<22} {cantidad:>3} x "
                f"S/ {producto.precio:>8.2f} = S/ {subtotal:>9.2f}"
            )
        print("-" * 58)
        print(f"TOTAL: S/ {self.calcular_total():.2f}")
        print(f"Estado: {'CONFIRMADA' if self.confirmada else 'PENDIENTE'}")
        print("=" * 58)

