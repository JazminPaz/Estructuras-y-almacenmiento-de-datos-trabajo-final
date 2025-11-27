# Importamos la librería sqlite3, que permite crear y gestionar bases de datos SQLite
# SQLite es una base de datos ligera que guarda la información en un solo archivo (.db)
import sqlite3


# ----------------------------
# CONEXIÓN Y CREACIÓN DE TABLA
# ----------------------------

# Conectamos (o creamos si no existe) una base de datos llamada "colectivo.db"
# Si el archivo no existe, SQLite lo crea automáticamente
conexion = sqlite3.connect("colectivo.db")

# Creamos un "cursor", que es el objeto que nos permite ejecutar comandos SQL (SELECT, INSERT, UPDATE, DELETE, etc.)
cursor = conexion.cursor()

# Ejecutamos una sentencia SQL para crear una tabla llamada "usuarios" si aún no existe
# Cada columna tiene un tipo de dato y restricciones (NOT NULL, UNIQUE, etc.)
cursor.execute('''
    CREATE TABLE IF NOT EXISTS usuarios (
        id INTEGER PRIMARY KEY AUTOINCREMENT,  -- identificador único que se incrementa automáticamente
        nombre TEXT NOT NULL,                  -- campo de texto obligatorio
        apellido TEXT NOT NULL,                -- campo de texto obligatorio
        dni TEXT UNIQUE NOT NULL,              -- campo de texto único (no se puede repetir)
        edad INTEGER NOT NULL                  -- campo numérico obligatorio
    )
''')

# Guardamos los cambios realizados (en este caso, la creación de la tabla)
conexion.commit()


# ----------------------------
# FUNCIONES CRUD
# ----------------------------

def crear_usuario():
    print("\n--- Ingreso de nuevo usuario ---")
    nombre = input("Nombre: ")
    apellido = input("Apellido: ")
    dni = input("DNI: ")
    edad = int(input("Edad: "))

    try:
        # INSERT INTO agrega una nueva fila en la tabla "usuarios"
        # Los signos de interrogación (?) se reemplazan por los valores dados, evitando errores de seguridad (inyección SQL)
        cursor.execute("INSERT INTO usuarios (nombre, apellido, dni, edad) VALUES (?, ?, ?, ?)",
                       (nombre, apellido, dni, edad))
        # Confirmamos (guardamos) los cambios en la base de datos
        conexion.commit()
        print("✅ Usuario agregado correctamente.\n")
    except sqlite3.IntegrityError:
        # Este error ocurre si el DNI ya existe (porque es UNIQUE)
        print("⚠️  Error: el DNI ya existe.\n")


def leer_usuarios():
    print("\n--- Lista de usuarios ---")

    # SELECT * FROM obtiene todos los registros (todas las filas y columnas) de la tabla
    cursor.execute("SELECT * FROM usuarios")

    # fetchall() devuelve una lista de tuplas con todos los registros encontrados
    usuarios = cursor.fetchall()

    if usuarios:
        for u in usuarios:
            print(f"ID: {u[0]} | Nombre: {u[1]} {u[2]} | DNI: {u[3]} | Edad: {u[4]}")
    else:
        print("No hay usuarios registrados.")
    print()


def actualizar_usuario():
    print("\n--- Actualizar usuario ---")
    dni = input("Ingrese el DNI del usuario a actualizar: ")
    nuevo_nombre = input("Nuevo nombre: ")
    nuevo_apellido = input("Nuevo apellido: ")
    nueva_edad = int(input("Nueva edad: "))

    # UPDATE modifica los campos de un usuario existente según el DNI ingresado
    cursor.execute("UPDATE usuarios SET nombre=?, apellido=?, edad=? WHERE dni=?",
                   (nuevo_nombre, nuevo_apellido, nueva_edad, dni))
    conexion.commit()

    # cursor.rowcount indica cuántas filas fueron afectadas por la consulta (sirve para saber si existía el registro)
    if cursor.rowcount > 0:
        print("✅ Usuario actualizado correctamente.\n")
    else:
        print("⚠️  No se encontró usuario con ese DNI.\n")


def eliminar_usuario():
    print("\n--- Eliminar usuario ---")
    dni = input("Ingrese el DNI del usuario a eliminar: ")

    # DELETE elimina registros según el valor de una condición (en este caso, el DNI)
    cursor.execute("DELETE FROM usuarios WHERE dni=?", (dni,))
    conexion.commit()

    if cursor.rowcount > 0:
        print("🗑️ Usuario eliminado correctamente.\n")
    else:
        print("⚠️  No se encontró usuario con ese DNI.\n")


# ----------------------------
# MENÚ PRINCIPAL
# ----------------------------

def menu():
    # Bucle principal del programa
    while True:
        print("===== SISTEMA DE USUARIOS DE LÍNEA DE COLECTIVO =====")
        print("1. Registrar nuevo usuario")
        print("2. Ver todos los usuarios")
        print("3. Actualizar usuario")
        print("4. Eliminar usuario")
        print("5. Salir")
        opcion = input("Seleccione una opción: ")

        # Según la opción elegida, llamamos a la función correspondiente
        if opcion == "1":
            crear_usuario()
        elif opcion == "2":
            leer_usuarios()
        elif opcion == "3":
            actualizar_usuario()
        elif opcion == "4":
            eliminar_usuario()
        elif opcion == "5":
            print("👋 Saliendo del programa...")
            break
        else:
            print("Opción inválida, intente nuevamente.\n")


# ----------------------------
# EJECUCIÓN PRINCIPAL
# ----------------------------
# Si el script se ejecuta directamente (no importado), se llama a la función menu()
if __name__ == "__main__":
    menu()

    # Cerramos la conexión con la base de datos al finalizar el programa
    conexion.close()
import sqlite3.py
