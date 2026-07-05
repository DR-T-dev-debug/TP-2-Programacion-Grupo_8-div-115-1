def filtrar_por_rol(usuarios: list, rol: str) -> list:
    """
    Devuelve una nueva lista con los usuarios que tienen el rol indicado.
    No modifica la lista original.
    """
    return [usuario for usuario in usuarios if usuario.get("rol") == rol]


def filtrar_por_desarrolladora(juegos: list, nombre: str) -> list:
    """
    Devuelve una nueva lista con los juegos publicados por la desarrolladora indicada.
    No modifica la lista original.
    """
    return [juego for juego in juegos if juego.get("desarrolladora") == nombre]


def buscar_juego(juegos: list, nombre: str) -> dict | None:
    """
    Recorre la lista de juegos y devuelve el dict del juego que coincide
    con el nombre, o None si no existe.
    """
    for juego in juegos:
        if juego.get("nombre") == nombre:
            return juego

    return None


def calcular_ventas(compras: list, desarrolladora: str) -> dict:
    """
    Recorre la lista de compras y calcula, para la desarrolladora indicada:
      - total_copias: cantidad de copias vendidas (una compra = una copia)
      - ingresos: suma del precio de todas esas compras

    Devuelve un dict {"total_copias": int, "ingresos": float}.
    """
    compras_desarrolladora = [
        compra for compra in compras if compra.get("desarrolladora") == desarrolladora
    ]

    total_copias = len(compras_desarrolladora)
    ingresos = sum(compra.get("precio", 0.0) for compra in compras_desarrolladora)

    return {"total_copias": total_copias, "ingresos": ingresos}


def obtener_biblioteca_jugador(compras: list, jugador: str) -> list:
    """
    Devuelve la lista de nombres de juegos comprados por el jugador indicado,
    a partir del historial de compras.
    """
    return [compra.get("juego") for compra in compras if compra.get("jugador") == jugador]


def publicar_juego(juegos: list, nuevo_juego: dict) -> list:
    """
    Devuelve una NUEVA lista de juegos con el nuevo_juego agregado al final.
    No modifica la lista original (evita el efecto secundario de .append()).
    """
    return juegos + [nuevo_juego]


def obtener_ventas_a_matriz(juegos: list, desarrolladora: str) -> list:
    """
    Construye la matriz de ventas de una desarrolladora a partir de la lista
    de juegos. Cada fila representa un juego y tiene exactamente 3 columnas:
        [precio (float), copias_vendidas (int), ingreso_total (float)]

    ingreso_total = precio * copias_vendidas
    """
    juegos_desarrolladora = filtrar_por_desarrolladora(juegos, desarrolladora)

    matriz = []
    for juego in juegos_desarrolladora:
        precio = juego.get("precio", 0.0)
        copias_vendidas = juego.get("copias_vendidas", 0)
        ingreso_total = precio * copias_vendidas

        matriz.append([precio, copias_vendidas, ingreso_total])

    return matriz
