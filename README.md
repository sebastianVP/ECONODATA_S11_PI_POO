# AULASTOCK - Proyecto de POO en Python
Proyecto didactico de la Sesion 11 de ECONODATA : **POO práctica y modelado**

## Objetivo

Construir un sistema de consola para administrar productos, inventario y ventas, aplicando:

- Clases y objetos
- Atributos y metodos
- `__init__` y `self`
- Responsabilidades clars.
- Composicion: una venta contiene referencias a objetos `Prducto`.
- Validaciones y manejo de excepciones
- Separacion del codigo en modulos.

## Requisitos
- Python 3.10 o superior
- Visual studio code
- Extension de Python de Microsoft de VS code
- No se requiere instalar ibrerias externas

## Abrir y Ejecutar
1. Descomprime el proyecto o clonalo del repositorio.
2. Abre en VS  Code la carpeta `ECONODOTA_S1_PI_POO`.
3. Abre un terminal: **Terminal>New Terminal**
4. Ejecuta: 
```bash
python main.py
```

## Estructura

## Funcionalidades
1. Listar productos
2. Registrar productos
3. Buscar por codigo
4. Actualizar existencias
5. Registrar ventas con uno o varios productos.
6. Descontar stock al confirmar una venta.
7. Consultar el valor total del inventario

El programa carga tres productos de demostracion al iniciar.

## Relacion entre clases
- `Producto`: mantiene los datos y operaciones de un producto.
-`Inventario`: administra una coeccion de objetos `Producto`.
-`Venta`: Representa una venta y contiene detalles que hacen referencia a objetos `Producto`.

## Reglas de Neogocio basicas:
- El codigo del producto no puede estar vacio ni repetirse.
- El nombre no puede estar vacio
- Precio y stock inicial no pueden ser negativos
- No se permite reducir el stock por debajo de cero.
- La cantidad de una venta debe ser un entero positivo.
- Una venta debe contener al menos un producto para confirmarse.
- Al confirmar una venta , se descuenta la existencias.
