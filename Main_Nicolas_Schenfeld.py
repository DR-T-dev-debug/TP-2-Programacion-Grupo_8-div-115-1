from Funciones_login import *
from Funciones_archivos import cargar_json 
from Funciones_archivos import guardar_json
from Funciones_datos_Nicolas_Schenfeld import *

usuarios = cargar_json("usuarios.json")
juegos = cargar_json("juegos.json")
compras = cargar_json("compras.json")
eliminados = cargar_json("eliminados.json")


usuario = iniciar_sesion(usuarios, 3, 3)

if usuario is None:
    print("ACCESO DENEGADO AL SISTEMA, PRUEBE MÁS TARDE")
else:
    print("Bienvenido al sistema")
    print(f"usuario = {usuario.get('usuario')}")
    print(f"rol = {usuario.get('rol')}")

    # A partir de acá van los menús por rol
