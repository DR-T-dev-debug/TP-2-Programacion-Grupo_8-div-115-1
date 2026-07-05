import json
import os


def cargar_json(nombre_archivo: str) -> list:
    """
    Lee un archivo .json y devuelve su contenido como lista de diccionarios.
    Si el archivo no existe, lo crea vacío para que el programa no falle
    la primera vez que se ejecuta.
    """
    if not os.path.exists(nombre_archivo):
        guardar_json(nombre_archivo, [])
        return []

    with open(nombre_archivo, "r", encoding="utf-8") as archivo:
        return json.load(archivo)


def guardar_json(nombre_archivo: str, datos: list) -> None:
    """
    Persiste una lista de diccionarios en el archivo .json indicado.
    Se llama después de toda operación que modifique datos.
    """
    with open(nombre_archivo, "w", encoding="utf-8") as archivo:
        json.dump(datos, archivo, indent=4, ensure_ascii=False)
