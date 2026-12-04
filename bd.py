from pathlib import Path
import sqlite3
#YYYY-MM-DD HH:MM:SS formato que debo seguir para recordarlo
#primero obtenemos el path del directorio a partir del path del archivo
RUTA_BD = Path(__file__).resolve().parent / "cazachollos.db"


class Usuario:
    def __init__(self, id_usuario: int, rol: str, nombre_de_usuario: str, email: str, telefono: str):
        self.id_usuario = id_usuario
        self.rol = rol
        self.nombre_de_usuario = nombre_de_usuario
        self.email = email
        self.telefono = telefono

def conectarBD():
    conexionBD = sqlite3.connect(RUTA_BD)
    conexionBD.execute("PRAGMA foreign_keys = ON;") # ejecuta con restricciones de claves foraneas activadas.
    conexionBD.row_factory = sqlite3.Row
    return conexionBD


def loginUsuario(nombre_de_usuario: str, contrasena: str):
    sqlQuery = """

               SELECT id_usuario, nombre_de_usuario, rol, email, telefono
               FROM Usuario
               WHERE nombre_de_usuario = ? AND contrasena = ? \
               """

    conexionBD = conectarBD()
    cursor = conexionBD.execute(sqlQuery, (nombre_de_usuario.strip(), contrasena))
    fila = cursor.fetchone()
    conexionBD.close()
    if fila is None:
        print("Usuario o contraseña incorrectos.")
        return None

    print("Usuario y contraseña correctos.")
    return Usuario(id_usuario=fila["id_usuario"], rol=fila["rol"], nombre_de_usuario=fila["nombre_de_usuario"], email=fila["email"], telefono=fila["telefono"])

def leer_datos_empresa():
    sqlQuery = """
    SELECT id_empresa,
           nombre_empresa, 
           cif_empresa, 
           direccion, 
           telefono, 
           email, 
           informacion_empresa
    FROM Datos_empresa
    """
    conexionBD = conectarBD()
    cursor = conexionBD.execute(sqlQuery)
    fila = cursor.fetchone()
    conexionBD.close()

    if fila is None:
        return None

    return fila

def actualizar_datosEmpresaBD(nombreEmpresa: str, direccionEmpresa: str, infoEmpresa: str):
    sqlQuery = """
               UPDATE Datos_empresa
               SET nombre_empresa      = ?,
                   direccion           = ?,
                   informacion_empresa = ?
               WHERE id_empresa = 1 \
               """

    conexionBD = conectarBD()
    conexionBD.execute(sqlQuery, (nombreEmpresa,direccionEmpresa,infoEmpresa))
    conexionBD.commit()
    conexionBD.close()



def leer_factorChollo(id_usuario: int):
    sqlQuery = """
    SELECT factor_chollo
        FROM Preferencias_usuario
        WHERE id_usuario = ?
    """
    conexionBD = conectarBD()
    cursor = conexionBD.execute(sqlQuery, (id_usuario,))
    fila = cursor.fetchone()
    conexionBD.close()

    if fila is None:
        return None

    return fila["factor_chollo"]


def actualizar_factorChollo(id_usuario: int, nuevo_factor: float):
    sqlQuery = """
    UPDATE Preferencias_usuario
        SET factor_chollo = ?
        WHERE id_usuario = ?
    """
    conexionBD = conectarBD()
    conexionBD.execute(sqlQuery, (nuevo_factor, id_usuario))
    conexionBD.commit()
    conexionBD.close()

#esta query al final sobra, ya que necesitaba mas datos de los q tenia en mente cuando escribi la query
# y la reescribi calcando la de anuncios actuales mas abajo, pero la dejo por si acaso
def leer_favoritos(id_usuario: int):
    sqlQuery = """
    SELECT
        a.id_anuncio,
        a.titulo,
        a.año_matriculacion,
        a.kilometros,
        a.cambio_marchas,
        a.estado_anuncio,
        m.nombre_modelo,
        m.potencia_cv,
        m.combustible,
        b.nombre_Marca,
        s.nombre_anunciante,
        s.tipo_vendedor,
        s.ubicacion
    FROM Favorito f
        JOIN Anuncio_limpio a ON f.id_anuncio = a.id_anuncio AND f.id_usuario = ?
        JOIN Modelo m ON a.id_modelo = m.id_modelo
        JOIN Marca b ON m.id_marca = b.id_marca
        JOIN Anunciante s ON a.id_anunciante = s.id_anunciante
    """
    conexionBD = conectarBD()
    cursor = conexionBD.execute(sqlQuery, (id_usuario,))
    filas = cursor.fetchall()
    conexionBD.close()

    if filas is None:
        return None

    return filas

def agregar_favorito(id_usuario: int, id_anuncio: int):
    sqlQuery = """
    INSERT OR IGNORE INTO Favorito (id_usuario, id_anuncio)
    VALUES (?, ?)
    """
    conexionBD = conectarBD()
    conexionBD.execute(sqlQuery, (id_usuario, id_anuncio))
    conexionBD.commit()
    conexionBD.close()

def eliminar_favorito(id_usuario: int, id_anuncio: int):
    sqlQuery = """
    DELETE FROM Favorito
    WHERE id_usuario = ? AND id_anuncio = ?
    """
    print(f"Eliminando favorito: id_usuario={id_usuario}, id_anuncio={id_anuncio}")
    conexionBD = conectarBD()
    conexionBD.execute(sqlQuery, (id_usuario, id_anuncio))
    conexionBD.commit()
    conexionBD.close()

def leer_marcas():
    sqlQuery = """
    SELECT id_marca, nombre_marca
    FROM Marca
    """
    conexionBD = conectarBD()
    cursor = conexionBD.execute(sqlQuery)
    filas = cursor.fetchall()
    conexionBD.close()

    if filas is None:
        return None

    return filas

def leer_modelos_marca(id_marca: int):
    sqlQuery = """
    SELECT id_modelo, nombre_modelo, potencia_cv, combustible
    FROM Modelo
    WHERE id_marca = ?
    """
    conexionBD = conectarBD()
    cursor = conexionBD.execute(sqlQuery, (id_marca,))
    filas = cursor.fetchall()
    conexionBD.close()

    if filas is None:
        return None

    return filas

def obtener_anuncios_actuales_modelo(id_modelo: int, id_usuario: int):
    sqlQuery = """
    SELECT
        a.id_anuncio,
        a.titulo,
        a.anio_matriculacion,
        a.kilometros,
        a.cambio_marchas,
        a.fecha_publicacion,
        a.estado_anuncio,
        b.nombre_Marca,
        m.nombre_modelo,
        s.nombre_anunciante,
        s.tipo_vendedor,
        s.ubicacion,
        s.telefono,
        s.email,
        h.precio AS precio_actual,
        f.id_anuncio AS id_fav
    FROM Anuncio_limpio a
    JOIN Modelo m
        ON a.id_modelo = m.id_modelo
        AND a.id_modelo = ?
        AND a.estado_anuncio = 'Activo'
    JOIN Marca b 
         ON m.id_marca = b.id_marca
    JOIN Anunciante s 
         ON a.id_anunciante = s.id_anunciante
    JOIN Historial_precios h
        ON h.id_anuncio = a.id_anuncio
        AND h.fecha_registro = (
            SELECT MAX(h2.fecha_registro)
            FROM Historial_precios h2
            WHERE h2.id_anuncio = a.id_anuncio
        )
    LEFT JOIN Favorito f    
        ON f.id_anuncio = a.id_anuncio
        AND f.id_usuario = ?
        
    ORDER BY a.fecha_publicacion DESC, a.id_anuncio DESC
    """ #LEFT JOIN para obtener si el anuncio es favorito del usuario sin eliminar anuncios que no sean favoritos
        # asi podemos marcar los anuncios favoritos mas tarde

    conexionBD = conectarBD()
    cursor = conexionBD.execute(sqlQuery, (id_modelo,id_usuario))
    filas = cursor.fetchall()
    conexionBD.close()
    return filas

#igual q la query anterior pero sin filtrar por model y con un join con favoritos para dejar fuera los no favoritos
def obtener_favoritos_actuales_usuario(id_usuario: int):
    sqlQuery = """
    SELECT
        a.id_anuncio,
        a.titulo,
        a.anio_matriculacion,
        a.kilometros,
        a.cambio_marchas,
        a.fecha_publicacion,
        a.estado_anuncio,
        b.nombre_Marca,
        m.nombre_modelo,
        s.nombre_anunciante,
        s.tipo_vendedor,
        s.ubicacion,
        s.telefono,
        s.email,
        h.precio AS precio_actual,
        f.id_anuncio AS id_fav
    FROM Favorito f
    JOIN Anuncio_limpio a
        ON f.id_anuncio = a.id_anuncio
    JOIN Modelo m
        ON a.id_modelo = m.id_modelo
    JOIN Marca b
        ON m.id_marca = b.id_marca
    JOIN Anunciante s
        ON a.id_anunciante = s.id_anunciante
    JOIN Historial_precios h
        ON h.id_anuncio = a.id_anuncio
        AND h.fecha_registro = (
            SELECT MAX(h2.fecha_registro)
            FROM Historial_precios h2
            WHERE h2.id_anuncio = a.id_anuncio
        )
    WHERE f.id_usuario = ?
      AND a.estado_anuncio = 'Activo'
    ORDER BY a.fecha_publicacion DESC, a.id_anuncio DESC
    """
    # Ejecuta la consulta pasando (id_usuario,)
    conexionBD = conectarBD()
    cursor = conexionBD.execute(sqlQuery, (id_usuario,))
    filas = cursor.fetchall()
    conexionBD.close()
    return filas