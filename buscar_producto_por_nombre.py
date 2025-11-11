# Datos de ejemplo
productos = [
    {'id': 1, 'nombre': 'iPhone 15', 'marca': 'Apple', 'categoria': 'Smartphone', 'precio': 999.99, 'stock': 10, 'disponible': True},
    {'id': 2, 'nombre': 'Samsung Galaxy S24', 'marca': 'Samsung', 'categoria': 'Smartphone', 'precio': 899.99, 'stock': 8, 'disponible': True},
    {'id': 3, 'nombre': 'MacBook Air M3', 'marca': 'Apple', 'categoria': 'Laptop', 'precio': 1299.99, 'stock': 5, 'disponible': True},
    {'id': 4, 'nombre': 'Dell XPS 13', 'marca': 'Dell', 'categoria': 'Laptop', 'precio': 1199.99, 'stock': 0, 'disponible': False},
    {'id': 5, 'nombre': 'Sony WH-1000XM5', 'marca': 'Sony', 'categoria': 'Audífonos', 'precio': 399.99, 'stock': 15, 'disponible': True}
]

def buscar_producto_por_nombre(productos, nombre_buscado):
    """
    Busca un producto por su nombre usando búsqueda lineal
    
    Args:
        productos: Lista de diccionarios de productos
        nombre_buscado: Nombre del producto a buscar
    
    Returns:
        dict: Producto encontrado o None si no se encuentra
    """
    for producto in productos:
        if producto['nombre'].lower() == nombre_buscado.lower():
            return producto
    return None

def buscar_producto_por_id(productos, id_buscado):
    """
    Busca un producto por su ID usando búsqueda lineal
    
    Args:
        productos: Lista de diccionarios de productos
        id_buscado: ID del producto a buscar
    
    Returns:
        dict: Producto encontrado o None si no se encuentra
    """
    for producto in productos:
        if producto['id'] == id_buscado:
            return producto
    return None

def buscar_productos_por_categoria(productos, categoria_buscada):
    """
    Busca todos los productos de una categoría específica
    
    Args:
        productos: Lista de diccionarios de productos
        categoria_buscada: Categoría a buscar
    
    Returns:
        list: Lista de productos que pertenecen a la categoría
    """
    productos_encontrados = []
    for producto in productos:
        if producto['categoria'].lower() == categoria_buscada.lower():
            productos_encontrados.append(producto)
    return productos_encontrados

def buscar_productos_por_marca(productos, marca_buscada):
    """
    Busca todos los productos de una marca específica
    
    Args:
        productos: Lista de diccionarios de productos
        marca_buscada: Marca a buscar
    
    Returns:
        list: Lista de productos que pertenecen a la marca
    """
    productos_encontrados = []
    for producto in productos:
        if producto['marca'].lower() == marca_buscada.lower():
            productos_encontrados.append(producto)
    return productos_encontrados

def buscar_productos_disponibles(productos):
    """
    Busca todos los productos que están disponibles (stock > 0 y disponible=True)
    
    Args:
        productos: Lista de diccionarios de productos
    
    Returns:
        list: Lista de productos disponibles
    """
    productos_disponibles = []
    for producto in productos:
        if producto['disponible'] and producto['stock'] > 0:
            productos_disponibles.append(producto)
    return productos_disponibles

# Pruebas de las funciones
print("=== PRUEBAS DE BÚSQUEDA LINEAL EN PRODUCTOS ===\n")

# Prueba 1: Búsqueda por nombre
print("1. Búsqueda por nombre:")
resultado = buscar_producto_por_nombre(productos, "MacBook Air M3")
print(f"   Buscando 'MacBook Air M3': {resultado}\n")

# Prueba 2: Búsqueda por ID
print("2. Búsqueda por ID:")
resultado = buscar_producto_por_id(productos, 2)
print(f"   Buscando ID 2: {resultado}\n")

# Prueba 3: Búsqueda por categoría
print("3. Búsqueda por categoría:")
resultados = buscar_productos_por_categoria(productos, "Laptop")
print(f"   Productos en categoría 'Laptop':")
for producto in resultados:
    print(f"   - {producto['nombre']} (${producto['precio']})")

# Prueba 4: Búsqueda por marca
print("\n4. Búsqueda por marca:")
resultados = buscar_productos_por_marca(productos, "Apple")
print(f"   Productos de marca 'Apple':")
for producto in resultados:
    print(f"   - {producto['nombre']} (${producto['precio']})")

# Prueba 5: Búsqueda de productos disponibles
print("\n5. Productos disponibles:")
resultados = buscar_productos_disponibles(productos)
print("   Productos con stock disponible:")
for producto in resultados:
    print(f"   - {producto['nombre']} (Stock: {producto['stock']})")

# Prueba 6: Búsqueda que no encuentra resultados
print("\n6. Búsquedas sin resultados:")
resultado = buscar_producto_por_nombre(productos, "Producto Inexistente")
print(f"   Buscando 'Producto Inexistente': {resultado}")

resultado = buscar_producto_por_id(productos, 99)
print(f"   Buscando ID 99: {resultado}")

# Función adicional: Búsqueda con filtros múltiples
def buscar_productos_con_filtros(productos, **filtros):
    """
    Busca productos aplicando múltiples filtros
    
    Args:
        productos: Lista de productos
        **filtros: Filtros a aplicar (ej: marca='Apple', categoria='Smartphone')
    
    Returns:
        list: Productos que cumplen con todos los filtros
    """
    productos_filtrados = []
    
    for producto in productos:
        cumple_filtros = True
        
        for clave, valor in filtros.items():
            if clave in producto:
                # Comparación case-insensitive para strings
                if isinstance(valor, str) and isinstance(producto[clave], str):
                    if producto[clave].lower() != valor.lower():
                        cumple_filtros = False
                        break
                else:
                    if producto[clave] != valor:
                        cumple_filtros = False
                        break
            else:
                cumple_filtros = False
                break
        
        if cumple_filtros:
            productos_filtrados.append(producto)
    
    return productos_filtrados

# Prueba de búsqueda con filtros múltiples
print("\n7. Búsqueda con filtros múltiples:")
resultados = buscar_productos_con_filtros(productos, marca='Apple', categoria='Smartphone')
print("   Productos Apple en categoría Smartphone:")
for producto in resultados:
    print(f"   - {producto['nombre']}")
    
    
#¿Cuál es la complejidad temporal ?
# La complejidad temporal de las búsquedas lineales es O(n), donde n es el número de productos en la lista.

# ¿En qué casos la búsqueda lineal es eficiente?        
# La búsqueda lineal es eficiente para listas pequeñas o cuando los elementos están distribuidos de manera uniforme

# ¿Cuándo sería mejor usar otro algoritmo de búsqueda?
# Sería mejor usar otro algoritmo de búsqueda, como la búsqueda binaria, cuando la lista  está ordenada y es grande, ya que la búsqueda binaria tiene una complejidad temporal de O(log n).

