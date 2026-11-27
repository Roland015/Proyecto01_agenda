# imortamos la libreria principal de la bd
import sqlite3

# creamos un archivo si no existe se crea solo
ARCHIVO = "agenda.db"

# creamos la funcion conectar
def conectar():
    """Abre la BDy asegura que la tabla existe"""
    conexion = sqlite3.connect(ARCHIVO)
    conexion.execute(
        """CREATE TABLE IF NOT EXISTS contactos (
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               nombre TEXT NOT NULL,
               telefono TEXT NOT NULL)"""
    )
    return conexion

# creamos la funcion de ejecutar
def ejecutar(instruccion, datos=()):
    """abre, hace el tranajo, guarda los cambios, y cierra siempre"""
    conexion = conectar()
    try:
        cursor = conexion.execute(instruccion, datos)
        # guardar cambios con commit
        conexion.commit()
        return cursor.fetchall(), cursor.rowcount
    finally:
        # cerramos la conexion
        conexion.close()
# ***************************************************************************************************
# creamos la funcion contacto
def crear_contacto(nombre, telefono):
    # agregamos capturador de errores
    try:
        ejecutar("INSERT INTO contactos (nombre, telefono) VALUES (?, ?)",(nombre, telefono))
        print(f"Se guardo a: {nombre}")
    except sqlite3.Error as error:
        print("No se pudo guardar: ", error)
# ***************************************************************************************************
# creamos la funcion leer
def ver_contacto():
    try:
        filas, _ = ejecutar("SELECT id, nombre, telefono FROM contactos")
        if not filas:
            print("La agenda esta vacia.")
            return
        for numero, nombre, telefono in filas:
            print(F" {nombre}. {nombre} - {telefono}")
    except sqlite3.Error as error:
        print("No se puede leer la agenda:", error)
# ***************************************************************************************************
# creamos la funcion de actualizar
def cambiar_telefono(numero, telefono_nuevo):
    try:
        _, afectados = ejecutar("UPDATE contactos SET telefono = ? WHERE id = ?", (telefono_nuevo, numero))
        # validaciones
        if afectados == 0:
            print(f"No existe el contacto numero: {numero}")
        else:
            print("El telefono actualizado")
    except sqlite3.Error as error:
        print("No se puede actualizar:", error)
# ***************************************************************************************************
# creamos la funcion para borrar 
def borrar_contacto(numero):
    try:
        _, afectados = ejecutar("DELETE FROM contactos WHERE id = ?", (numero,))
        # validaciones 
        if afectados == 0:
            print(f"No existe el contacto numero {numero}")
        else:
            print("Contacto Borrado...")
    except sqlite3.Error as error:
        print("No se puede borrar: ", error)
# ***************************************************************************************************
#  salida de la informacion 
if __name__ == "__main__":
    print("===== CREAR =====")
    # crear_contacto("Daniel Thomas","6699-1268")
    # crear_contacto("Maria Lopez","6596-3600")
    # crear_contacto("José Diaz","60066-3600")
    # crear_contacto("Marta Jaen","6933-1400")
    # crear_contacto("Saul Garcia","6139-1230")

    print("===== LEER =====")
    # ver_contacto()

    print("===== ACTUALIZAR =====")
    # cambiar_telefono()

    print("===== BORRAR =====")
    borrar_contacto(5) #se borro el contacto numero 5

    print("===== RESULTADO FINAL =====")
    ver_contacto()