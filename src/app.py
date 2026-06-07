from utils import db_connect
engine = db_connect()

import os
# Definir ruta de los datos descargados
data_dir = 'ruta/a/tu/carpeta/train'

# Verificar existencia de la carpeta
if os.path.exists(data_dir):
    files = os.listdir(data_dir)
    print(f"Dataset cargado. Total de archivos: {len(files)}")
else:
    print("Directorio no encontrado.")


import os

# 1. Imprime dónde está ejecutándose el script
current_path = os.getcwd()
print(f"Directorio de trabajo actual: {current_path}")

# 2. Lista lo que hay en ese directorio
print(f"Contenido de la carpeta: {os.listdir(current_path)}")

# 3. Ajusta 'data_dir' según lo que veas arriba
# Si ves una carpeta llamada 'train', la ruta es:
data_dir = os.path.join(current_path, 'train') 

if os.path.exists(data_dir):
    print(f"¡Éxito! Ruta encontrada: {data_dir}")
else:
    print(f"Error: Aún no encuentro la carpeta 'train' en {data_dir}. Verifica si está dentro de otra carpeta.")

    import os

# Definimos la ruta base como la carpeta 'data' que aparece en tu listado
base_dir = os.path.join(os.getcwd(), 'data')
data_dir = os.path.join(base_dir, 'train')

# Verificación de la estructura real
if os.path.exists(data_dir):
    files = os.listdir(data_dir)
    print(f"¡Éxito! Ruta encontrada en: {data_dir}")
    print(f"Primeros 5 archivos encontrados: {files[:5]}")
else:
    print(f"No se encontró 'train' dentro de 'data'. Contenido de 'data': {os.listdir(base_dir)}")