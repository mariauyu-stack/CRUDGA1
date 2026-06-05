# MJUT
# login.py
from conexion import conectar_bd
import restaurante



def autenticar_usuario():
    print("\n----------------------------------------")
    print("                   LOGIN          ")
    txt_usuario = input("Ingresa tu usuario: ")
    txt_clave = input("Ingresa tu contraseña: ")
    
    conexion = conectar_bd()
    if not conexion:
        return
        
    db_cursor = conexion.cursor()
    
    # Consulta de coincidencia de cuenta en la base de datos
    sql_check = "SELECT rol FROM usuarios WHERE username = %s AND password = %s"
    db_cursor.execute(sql_check, (txt_usuario, txt_clave))
    registro = db_cursor.fetchone()
    
    db_cursor.close()
    conexion.close()
    
    if registro:
        rol_detectado = registro[0]
        print(f"\n>>> Acceso concedido. Rol asignado: {rol_detectado.upper()}\n")
        # Al loguearse con éxito, entra directo al restaurante
        restaurante.ejecutar_panel(rol_detectado)
    else:
        print("\n>>> Datos incorrectos. No se pudo iniciar sesión.")