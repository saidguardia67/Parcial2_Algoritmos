
import random
import time
from dataclasses import dataclass

# ==========================================
# PARCIAL 2 - ALGORITMOS DE ORDENAMIENTO
# Gestion de productos de una tienda online
# ==========================================

random.seed(42)

# PARTE 1: MODELO DE DATOS

@dataclass
class Producto:
    id: int
    nombre: str
    precio: float
    categoria: str
    stock: int
    calificacionPromedio: float


nombres = [
    "Laptop Lenovo", "Mouse Gamer", "Teclado Mecanico",
    "Monitor Samsung", "Camisa Algodon", "Pantalon Jeans",
    "Libro Python", "Libro Java", "Silla Oficina",
    "Mesa Madera", "Audifonos Bluetooth", "Tablet Samsung",
    "Celular Xiaomi", "Reloj Digital", "Lampara LED",
    "Mochila Escolar", "Zapatos Deportivos", "Impresora HP",
    "Disco SSD", "Memoria USB", "Ventilador",
    "Microondas", "Cafetera", "Licuadora", "Parlante Bluetooth"
]

categorias = [
    "Electronica", "Ropa", "Libros", "Hogar"
]

productos = []

for i in range(1, 51):
    productos.append(Producto(
        id=i,
        nombre=random.choice(nombres),
        precio=round(random.uniform(5, 1500), 2),
        categoria=random.choice(categorias),
        stock=random.randint(0, 100),
        calificacionPromedio=round(random.uniform(1, 5), 2)
    ))

print("=" * 65)
print("PARCIAL 2: GESTION DE PRODUCTOS")
print("=" * 65)

print("\nPARTE 1: GENERACION DE 50 PRODUCTOS")
for p in productos:
    print(p)

# PARTE 2: ALGORITMOS DE ORDENAMIENTO

def insertion_sort(datos, clave, reverse=False):
    arr = datos.copy()
    for i in range(1, len(arr)):
        actual = arr[i]
        j = i - 1

        while j >= 0:
            a = clave(arr[j])
            b = clave(actual)
            if (a < b if reverse else a > b):
                arr[j + 1] = arr[j]
                j -= 1
            else:
                break

        arr[j + 1] = actual
    return arr


def merge_sort(datos, clave, reverse=False):
    if len(datos) <= 1:
        return datos.copy()

    medio = len(datos) // 2
    izquierda = merge_sort(datos[:medio], clave, reverse)
    derecha = merge_sort(datos[medio:], clave, reverse)

    resultado = []
    i = j = 0

    while i < len(izquierda) and j < len(derecha):
        a = clave(izquierda[i])
        b = clave(derecha[j])

        if (a >= b if reverse else a <= b):
            resultado.append(izquierda[i])
            i += 1
        else:
            resultado.append(derecha[j])
            j += 1

    resultado.extend(izquierda[i:])
    resultado.extend(derecha[j:])
    return resultado


def quick_sort(datos, clave, reverse=False):
    arr = datos.copy()

    def ordenar(inicio, fin):
        if inicio >= fin:
            return

        pivote = clave(arr[fin])
        i = inicio - 1

        for j in range(inicio, fin):
            valor = clave(arr[j])
            if (valor >= pivote if reverse else valor <= pivote):
                i += 1
                arr[i], arr[j] = arr[j], arr[i]

        arr[i + 1], arr[fin] = arr[fin], arr[i + 1]
        posicion = i + 1

        ordenar(inicio, posicion - 1)
        ordenar(posicion + 1, fin)

    ordenar(0, len(arr) - 1)
    return arr


algoritmos = [
    ("Insertion Sort", insertion_sort),
    ("Merge Sort", merge_sort),
    ("Quick Sort", quick_sort)
]

criterios = [
    ("Precio ascendente", lambda p: p.precio, False),
    ("Calificacion descendente",
     lambda p: p.calificacionPromedio, True)
]

print("\nPARTE 2: RESULTADOS DE ORDENAMIENTO")
print("-" * 65)

for nombre_criterio, clave, reversa in criterios:
    print("\nCriterio:", nombre_criterio)
    print("{:<20} {:>18}".format("Algoritmo", "Tiempo (ms)"))

    for nombre_algoritmo, algoritmo in algoritmos:
        inicio = time.perf_counter()
        ordenados = algoritmo(productos, clave, reversa)
        fin = time.perf_counter()

        tiempo = (fin - inicio) * 1000

        print("{:<20} {:>18.6f}".format(
            nombre_algoritmo, tiempo
        ))

    print("Primeros 5 productos:")
    for p in ordenados[:5]:
        print(p.nombre, "| Precio:", p.precio,
              "| Calificacion:", p.calificacionPromedio)

# PARTE 3: BUSQUEDA BINARIA POR ID

def busqueda_binaria(datos, objetivo):
    izquierda = 0
    derecha = len(datos) - 1

    while izquierda <= derecha:
        medio = (izquierda + derecha) // 2

        if datos[medio].id == objetivo:
            return datos[medio]

        elif datos[medio].id < objetivo:
            izquierda = medio + 1

        else:
            derecha = medio - 1

    return None


productos_id = merge_sort(productos, lambda p: p.id)

ids_existentes = random.sample(range(1, 51), 10)
ids_inexistentes = random.sample(range(51, 101), 10)

print("\nPARTE 3: BUSQUEDA BINARIA")
print("\n10 BUSQUEDAS DE IDS EXISTENTES")

inicio = time.perf_counter()

for identificador in ids_existentes:
    resultado = busqueda_binaria(productos_id, identificador)
    print("ID:", identificador, "Encontrado:", resultado is not None)

fin = time.perf_counter()
tiempo_existentes = (fin - inicio) * 1000

print("\n10 BUSQUEDAS DE IDS INEXISTENTES")

inicio = time.perf_counter()

for identificador in ids_inexistentes:
    resultado = busqueda_binaria(productos_id, identificador)
    print("ID:", identificador, "Encontrado:", resultado is not None)

fin = time.perf_counter()
tiempo_inexistentes = (fin - inicio) * 1000

print("\nTiempo total busquedas existentes:",
      round(tiempo_existentes, 6), "ms")
print("Tiempo total busquedas inexistentes:",
      round(tiempo_inexistentes, 6), "ms")

# BUSQUEDA LINEAL POR NOMBRE

def busqueda_lineal(datos, texto):
    return [
        p for p in datos
        if texto.lower() in p.nombre.lower()
    ]


consultas_positivas = [
    p.nombre.split()[0] for p in productos[:10]
]

consultas_negativas = [
    "ComputadoraEspecial", "ProductoInexistente",
    "TelevisorXYZ", "CamaraEspecial", "ZapatoInvisible",
    "LibroDesconocido", "MesaInexistente",
    "CelularFalso", "RopaInventada", "ArticuloXYZ"
]

print("\nBUSQUEDA LINEAL POR NOMBRE")

inicio = time.perf_counter()

for texto in consultas_positivas:
    resultado = busqueda_lineal(productos, texto)
    print(texto, ":", len(resultado), "resultado(s)")

fin = time.perf_counter()
tiempo_nombre_positivo = (fin - inicio) * 1000

inicio = time.perf_counter()

for texto in consultas_negativas:
    resultado = busqueda_lineal(productos, texto)
    print(texto, ":", len(resultado), "resultado(s)")

fin = time.perf_counter()
tiempo_nombre_negativo = (fin - inicio) * 1000

print("\nTiempo de busquedas positivas:",
      round(tiempo_nombre_positivo, 6), "ms")
print("Tiempo de busquedas negativas:",
      round(tiempo_nombre_negativo, 6), "ms")

# CONCLUSIONES

print("\n" + "=" * 65)
print("CONCLUSIONES")
print("=" * 65)

print("""
1. Se generaron 50 productos con atributos aleatorios y coherentes.

2. Se implementaron Insertion Sort, Merge Sort y Quick Sort.

3. Los productos se ordenaron por precio ascendente y
   calificacion descendente.

4. Merge Sort y Quick Sort tienen complejidad promedio
   O(n log n), mientras que Insertion Sort tiene O(n²).

5. La busqueda binaria es eficiente para buscar por ID
   porque trabaja sobre datos previamente ordenados.

6. La busqueda lineal por nombre revisa los productos
   hasta encontrar coincidencias parciales.

7. En un catalogo grande se pueden utilizar indices
   para optimizar las busquedas.
""")

print("FIN DEL PROGRAMA")
