import os
import subprocess


def codificar_dato(dato: str) -> str:
    """
    Codifica un dato (por ejemplo una contraseña)
    Recorre cada caracter, obtiene su código ASCII con ord(), le suma un
    desplazamiento fijo (similar a un cifrado César) y arma un string
    con códigos separados por '-'.
    """
    desplazamiento = 5
    codigo = ""

    for caracter in dato:
        codigo += str(ord(caracter) + desplazamiento) + "-"

    return codigo


def limpiar_consola() -> None:
    if os.name == 'nt':  # WINDOWS
        subprocess.run('cls', shell=True)
    print("")


def ingresar_cadena(mensaje: str, mensaje_error: str, minimo_caracteres: int) -> str:
    cadena = input(mensaje)

    while len(cadena) < minimo_caracteres:
        print(mensaje_error)
        cadena = input(mensaje)

    return cadena


def ingresar_dato_sensible(mensaje: str, mensaje_error: str, minimo_caracteres: int) -> str:
    """
    Pide una contraseña por input() y devuelve su versión codificada con codificar_dato().
    """
    dato_sensible = input(mensaje)

    while len(dato_sensible) < minimo_caracteres:
        print(mensaje_error)
        dato_sensible = input(mensaje)

    return codificar_dato(dato_sensible)


def buscar_usuario(lista_usuarios: list, nombre_usuario: str) -> dict | None:
    """recibe la lista de usuarios y devuelve el dict encontrado o None."""
    for usuario in lista_usuarios:
        if nombre_usuario == usuario.get("usuario"):
            return usuario

    return None


def verificar_usuario(lista_usuarios: list, nombre_usuario: str, clave_codificada: str) -> bool:
    """no modifica la lista, solo verifica coincidencia usuario/contraseña."""
    usuario_encontrado = buscar_usuario(lista_usuarios, nombre_usuario)

    if usuario_encontrado is None:
        return False

    return usuario_encontrado.get("contraseña") == clave_codificada


def iniciar_sesion(lista_usuarios: list, caracteres_usuario: int, caracteres_clave: int,
                    mensaje_error: str = "credenciales incorrectas", cantidad_intentos: int = 3) -> dict | None:
    intentos = 0
    nombre_usuario = ingresar_cadena(
        "Ingrese el nombre de usuario: ",
        f"La cadena debe tener al menos {caracteres_usuario} caracteres",
        caracteres_usuario
    )
    clave = ingresar_dato_sensible(
        "Ingrese la contraseña: ",
        f"La contraseña debe tener al menos {caracteres_clave} caracteres",
        caracteres_clave
    )

    while verificar_usuario(lista_usuarios, nombre_usuario, clave) == False:
        limpiar_consola()
        intentos += 1
        if intentos == cantidad_intentos:
            limpiar_consola()
            print("Se quedo sin intentos")
            return None

        print(mensaje_error)

        nombre_usuario = ingresar_cadena(
            "Ingrese el nombre de usuario: ",
            f"La cadena debe tener al menos {caracteres_usuario} caracteres",
            caracteres_usuario
        )
        clave = ingresar_dato_sensible(
            "Ingrese la contraseña: ",
            f"La contraseña debe tener al menos {caracteres_clave} caracteres",
            caracteres_clave
        )

    usuario_encontrado = buscar_usuario(lista_usuarios, nombre_usuario)

    return usuario_encontrado
