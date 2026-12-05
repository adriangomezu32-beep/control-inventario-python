
# UNIVERSIDAD NACIONAL ABIERTA Y A DISTANCIA - UNAD
# Curso: Fundamentos de Programacion
# Fase 5 - Evaluacion Final 
# Problema 3: Control de inventario y reabastecimiento
# estudiante: Adrian Gomez

# Matriz para almacenar los productos
inventario = []


# Funcion para calcular la cantidad que se debe solicitar
def calcular_stock(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0

    return cantidad


# Programa principal
print("==========================================")
print("       CONTROL DE INVENTARIO")
print("==========================================")

# Solicitar la cantidad de productos
cantidad_productos = 0

while cantidad_productos < 5:
    cantidad_productos = int(input("Ingrese la cantidad de productos (minimo 5): "))

    if cantidad_productos < 5:
        print("Debe registrar como minimo 5 productos.")


# Registrar los productos
for i in range(cantidad_productos):

    print("\nRegistro del producto", i + 1)
    print("------------------------------------------")

    codigo = input("Ingrese el codigo del producto: ")
    nombre = input("Ingrese el nombre del producto: ")
    stock_actual = int(input("Ingrese el stock actual: "))
    stock_minimo = int(input("Ingrese el stock minimo: "))

    # Guardar los datos en la matriz
    producto = [codigo, nombre, stock_actual, stock_minimo]
    inventario.append(producto)


# Mostrar el reporte del inventario
print("\n==========================================")
print("          REPORTE DE INVENTARIO")
print("==========================================")

for producto in inventario:

    codigo = producto[0]
    nombre = producto[1]
    stock_actual = producto[2]
    stock_minimo = producto[3]

    # Calcular la cantidad que se debe solicitar
    cantidad = calcular_stock(stock_actual, stock_minimo)

    print("------------------------------------------")
    print("Codigo:", codigo)
    print("Producto:", nombre)
    print("Stock actual:", stock_actual)
    print("Stock minimo:", stock_minimo)
    print("Cantidad a solicitar:", cantidad)

    if cantidad > 0:
        print("Estado: Necesita reabastecimiento")
    else:
        print("Estado: Stock suficiente")

print("------------------------------------------")
print("Total de productos registrados:", len(inventario))
print("Proceso de inventario finalizado.")
print("==========================================")
