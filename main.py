from inventario.servicio import Inventario
from inventario.modelos import Producto
from inventario.ventas import Venta

def cargar_datos_demo(inventario):
    """Carga productos de ejemplo para faciiar la primera ejecución"""
    if inventario.listar_productos():
        return

    inventario.registrar_producto(Producto("P001","Laptop",2500.00, 10))
    inventario.registrar_producto(Producto("P002","Mouse",50.00, 25))
    inventario.registrar_producto(Producto("P003","Teclado",80.00, 15))

def mostrar_menu():
    print("\n" + "=" * 48)
    print("       AULASTOCK - SISTEMA DE INVENTARIO")
    print("=" * 48)
    print("1. Listar productos")
    print("2. Registrar producto")
    print("3. Buscar producto")
    print("4. Actualizar stock")
    print("5. Registrar venta")
    print("6. Mostrar valor total del inventario")
    print("0. Salir")
    print("-" * 48)

def leer_float(mensaje):
    while True:
        try: 
            return float(input(mensaje))
        except ValueError:
            print("Ingresa un numero valido.")

def leer_entero(mensaje):
    while True:
        try: 
            return int(input(mensaje))
        except ValueError:
            print("Ingresa un numero valido.")

def listar_productos(inventario):    
    productos = inventario.listar_productos()
    if not productos:
        print("No hay productos registrados.")
        return

    print("\nCÓDIGO  PRODUCTO              PRECIO       STOCK       VALOR")
    print("-" * 68)
    for producto in productos:
        print(
            f"{producto.codigo:<8}"
            f"{producto.nombre[:20]:<22}"
            f"S/ {producto.precio:>8.2f}  "
            f"{producto.stock:>5}   "
            f"S/ {producto.calcular_valor():>9.2f}"
        )

def registrar_producto(inventario):
    print("\n--- REGISTRAR PRODUCTO ---")
    codigo = input("Código: ").strip().upper()
    nombre = input("Nombre: ").strip()
    precio = leer_float("Precio unitario (S/): ")
    stock = leer_entero("Stock inicial: ")

    try:
        producto = Producto(codigo, nombre, precio, stock)
        inventario.registrar_producto(producto)
        print("Producto registrado correctamente.")
    except ValueError as error:
        print(f"No se pudo registrar: {error}")

def buscar_producto(inventario):
    codigo = input("Código del producto: ").strip().upper()
    producto = inventario.buscar_por_codigo(codigo)
    if producto:
        producto.mostrar_informacion()
    else:
        print("No se encontró un producto con ese código.")

def actualizar_stock(inventario):
    codigo = input("Código del producto: ").strip().upper()
    producto = inventario.buscar_por_codigo(codigo)
    if not producto:
        print("Producto no encontrado.")
        return

    cantidad = leer_entero("Cantidad a agregar (usa un número negativo para retirar): ")
    try:
        producto.actualizar_stock(cantidad)
        print("Stock actualizado.")
        producto.mostrar_informacion()
    except ValueError as error:
        print(f"No se pudo actualizar: {error}")

def registrar_venta(inventario):
    print("\n--- REGISTRAR VENTA ---")
    cliente = input("Nombre del cliente: ").strip()
    if not cliente:
        print("El nombre del cliente es obligatorio.")
        return

    venta = Venta(cliente)

    while True:
        codigo = input("Código del producto (ENTER para finalizar): ").strip().upper()
        if not codigo:
            break

        producto = inventario.buscar_por_codigo(codigo)
        if not producto:
            print("Producto no encontrado.")
            continue

        cantidad = leer_entero("Cantidad: ")
        try:
            venta.agregar_producto(producto, cantidad)
            print("Producto agregado a la venta.")
        except ValueError as error:
            print(f"No se pudo agregar: {error}")

    if not venta.detalles:
        print("Venta cancelada: no se agregaron productos.")
        return

    try:
        venta.confirmar()
        print("\nVENTA REGISTRADA")
        venta.mostrar_resumen()
    except ValueError as error:
        print(f"No se pudo confirmar la venta: {error}")



def main():
    inventario = Inventario()
    cargar_datos_demo(inventario)

    while True:
        mostrar_menu()
        opcion = input("Selecciona una opción: ").strip()

        if opcion == "1":
            listar_productos(inventario)
        elif opcion == "2":
            registrar_producto(inventario)
        elif opcion == "3":
            buscar_producto(inventario)
        elif opcion == "4":
            actualizar_stock(inventario)
        elif opcion == "5":
            registrar_venta(inventario)
        elif opcion == "6":
            print(f"Valor total: S/ {inventario.calcular_valor_total():,.2f}")
        elif opcion == "0":
            print("Gracias por utilizar AULASTOCK.")
            break
        else:
            print("Opción no válida. Intenta nuevamente.")


if __name__ == "__main__":
    main()