# Importación de módulos
import csv
import os


# Nombre del archivo CSV
nombre_archivo = 'productos.csv'


# Función para obtener los productos del archivo CSV
def obtenerProductos():
    productos = []
    try:
        with open(nombre_archivo, newline='', encoding='utf-8') as archivo:
            lector = csv.DictReader(archivo)
            for fila in lector:
                productos.append({
                    "nombre": fila["nombre"],
                    "precio": float(fila["precio"])
                })
    except FileNotFoundError:
        print(f"⚠️ El archivo '{nombre_archivo}' no existe.")
    return productos


# Función que muestra los productos
def mostrar_productos():
    print('===== Listado de productos =====')
    productos = obtenerProductos()

    if not productos:
        print('No hay productos para mostrar.')
        return

    print('===== Productos =====')
    for p in productos:
        print(f"{p['nombre']} - ${p['precio']:.2f}")


# Función para mostrar el menú
def menu():
    while True:
        print('\nMENU DE OPCIONES')
        print('=' * 50)
        print('1 - Mostrar productos')
        print('2 - Agregar productos')
        print('3 - Editar precio de los productos')
        print('4 - Eliminar productos')
        print('0 - Salir')
        print('=' * 50)

        opcion = input('Ingresa una opción: ').strip()

        match opcion:
            case '1':
                mostrar_productos()
            case '2':
                print('Aca se mostrará la funcionalidad cuando esté lista')
            case '3':
                print('Aca se mostrará la funcionalidad cuando esté lista')
            case '4':
                print('Aca se mostrará la funcionalidad cuando esté lista')
            case '0':
                print('Saliste del programa')
                break
            case _:
                print('Opción incorrecta')


# Llamado al menú principal
menu()
