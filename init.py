import os
import shutil

# Carpeta que quieres organizar
carpeta = input("Ingresa la ruta de la carpeta: ").strip('"')

# Recorrer archivos
for archivo in os.listdir(carpeta):
    ruta_archivo = os.path.join(carpeta, archivo)

    # Verificar que sea archivo
    if os.path.isfile(ruta_archivo):

        # Obtener extensión
        nombre, extension = os.path.splitext(archivo)

        # Quitar el punto y manejar archivos sin extensión
        extension = extension[1:].lower()

        if extension == "":
            extension = "sin_extension"

        # Crear carpeta destino
        carpeta_destino = os.path.join(carpeta, extension)

        if not os.path.exists(carpeta_destino):
            os.makedirs(carpeta_destino)

        # Mover archivo
        destino = os.path.join(carpeta_destino, archivo)

        shutil.move(ruta_archivo, destino)

        print(f"Movido: {archivo} -> {carpeta_destino}")

print("Archivos organizados correctamente.")