# ============================================================
# SISTEMA SENCILLO DE CITAS PARA CLÍNICA
# Almacena la información en un archivo de texto (.txt)
# ============================================================

import os
from datetime import datetime

# Nombre del archivo donde se guardarán las citas
ARCHIVO = "citas_clinica.txt"

# ----------------------------------------------------------
# Función para crear el archivo si no existe
# ----------------------------------------------------------
def crear_archivo():
    if not os.path.exists(ARCHIVO):
        with open(ARCHIVO, "w", encoding="utf-8") as f:
            f.write("ID | NOMBRE_PACIENTE | FECHA | HORA | MOTIVO | TELEFONO\n")
            f.write("-" * 70 + "\n")
        print("\n✅ Archivo de citas creado correctamente.")
    else:
        print("\nℹ️  El archivo de citas ya existe.")


# ----------------------------------------------------------
# Función para agregar una nueva cita
# ----------------------------------------------------------
def agregar_cita():
    print("\n--- REGISTRAR NUEVA CITA ---")
    
    nombre = input("Nombre del paciente: ").strip()
    if not nombre:
        print("❌ El nombre no puede estar vacío.")
        return

    fecha = input("Fecha (DD/MM/AAAA): ").strip()
    hora = input("Hora (HH:MM): ").strip()
    motivo = input("Motivo de la cita: ").strip()
    telefono = input("Teléfono de contacto: ").strip()

    # Generar un ID simple basado en la cantidad de líneas
    try:
        with open(ARCHIVO, "r", encoding="utf-8") as f:
            lineas = f.readlines()
            # Restamos 2 por el encabezado y la línea de guiones
            nuevo_id = len(lineas) - 1
            if nuevo_id < 1:
                nuevo_id = 1
    except FileNotFoundError:
        crear_archivo()
        nuevo_id = 1

    # Guardar la cita en el archivo
    with open(ARCHIVO, "a", encoding="utf-8") as f:
        f.write(f"{nuevo_id} | {nombre} | {fecha} | {hora} | {motivo} | {telefono}\n")

    print(f"\n✅ Cita registrada con éxito (ID: {nuevo_id})")


# ----------------------------------------------------------
# Función para consultar / listar todas las citas
# ----------------------------------------------------------
def consultar_todas():
    print("\n--- LISTADO DE TODAS LAS CITAS ---")
    
    if not os.path.exists(ARCHIVO):
        print("❌ No existe el archivo de citas. Primero crea o agrega una cita.")
        return

    with open(ARCHIVO, "r", encoding="utf-8") as f:
        contenido = f.read()

    if len(contenido.strip().splitlines()) <= 2:
        print("📭 No hay citas registradas todavía.")
    else:
        print(contenido)


# ----------------------------------------------------------
# Función para buscar citas por nombre de paciente
# ----------------------------------------------------------
def buscar_por_nombre():
    print("\n--- BUSCAR CITA POR NOMBRE ---")
    
    if not os.path.exists(ARCHIVO):
        print("❌ No existe el archivo de citas.")
        return

    nombre_buscar = input("Escribe el nombre (o parte del nombre) del paciente: ").strip().lower()

    if not nombre_buscar:
        print("❌ Debes escribir un nombre.")
        return

    encontradas = []
    with open(ARCHIVO, "r", encoding="utf-8") as f:
        lineas = f.readlines()

    # Saltar encabezado (primeras 2 líneas)
    for linea in lineas[2:]:
        if nombre_buscar in linea.lower():
            encontradas.append(linea.strip())

    if encontradas:
        print(f"\n🔎 Se encontraron {len(encontradas)} cita(s):\n")
        print("ID | NOMBRE_PACIENTE | FECHA | HORA | MOTIVO | TELEFONO")
        print("-" * 70)
        for cita in encontradas:
            print(cita)
    else:
        print("\n📭 No se encontraron citas con ese nombre.")


# ----------------------------------------------------------
# Función para agregar información extra a una cita existente
# (simplemente agrega una nota al final del archivo)
# ----------------------------------------------------------
def agregar_nota():
    print("\n--- AGREGAR NOTA / INFORMACIÓN EXTRA ---")
    
    if not os.path.exists(ARCHIVO):
        print("❌ No existe el archivo de citas.")
        return

    nota = input("Escribe la nota o información adicional: ").strip()
    if not nota:
        print("❌ La nota no puede estar vacía.")
        return

    fecha_hora = datetime.now().strftime("%d/%m/%Y %H:%M")
    
    with open(ARCHIVO, "a", encoding="utf-8") as f:
        f.write(f"\n[NOTA {fecha_hora}] {nota}\n")

    print("\n✅ Nota agregada correctamente al archivo.")


# ----------------------------------------------------------
# Menú principal
# ----------------------------------------------------------
def menu():
    while True:
        print("\n" + "="*50)
        print("   SISTEMA DE CITAS - CLÍNICA")
        print("="*50)
        print("1. Crear archivo de citas (si no existe)")
        print("2. Registrar nueva cita")
        print("3. Consultar todas las citas")
        print("4. Buscar cita por nombre de paciente")
        print("5. Agregar nota / información extra")
        print("6. Salir")
        print("="*50)

        opcion = input("Elige una opción (1-6): ").strip()

        if opcion == "1":
            crear_archivo()
        elif opcion == "2":
            # Asegurarse de que el archivo exista antes de agregar
            if not os.path.exists(ARCHIVO):
                crear_archivo()
            agregar_cita()
        elif opcion == "3":
            consultar_todas()
        elif opcion == "4":
            buscar_por_nombre()
        elif opcion == "5":
            agregar_nota()
        elif opcion == "6":
            print("\n👋 ¡Hasta luego! Programa finalizado.")
            break
        else:
            print("\n❌ Opción no válida. Intenta de nuevo.")


# ----------------------------------------------------------
# Punto de entrada del programa
# ----------------------------------------------------------
if __name__ == "__main__":
    menu()
