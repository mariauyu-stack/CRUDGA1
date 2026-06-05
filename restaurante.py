# MJUT
# restaurante.py
from conexion import conectar_bd


# Operación: Mostrar Catálogo 

def listar_productos():
    conexion = conectar_bd()
    if not conexion: return
    
    db_cursor = conexion.cursor()
    db_cursor.execute("SELECT id, nombre, precio FROM platillos")
    registros = db_cursor.fetchall()
    
    if not registros:
        print("\n[!] El catálogo de alimentos está vacío actualmente.\n")
    else:
        print("\n[ LISTA DE PRODUCTOS DISPONIBLES ]")
        print("----------------------------------------")
        for item in registros:
            print(f"ID: {item[0]} | {item[1]} -> Precio: ${item[2]:.2f}")
        print("----------------------------------------\n")
        
    db_cursor.close()
    conexion.close()



# Operación: Generar Orden (Solo Clientes)

def registrar_pedido():
    listar_productos()
    print("[ NUEVA ORDEN ]")
    try:
        codigo_item = int(input("Digita el ID del producto: "))
        unidades = int(input("Digita la cantidad requerida: "))
    except ValueError:
        print("\n[!] Error: Debes ingresar valores numéricos enteros.\n")
        return

    conexion = conectar_bd()
    if not conexion: return
    
    db_cursor = conexion.cursor()
    db_cursor.execute("SELECT nombre, precio FROM platillos WHERE id = %s", (codigo_item,))
    producto = db_cursor.fetchone()
    
    db_cursor.close()
    conexion.close()
    
    if producto:
        nombre_prod = producto[0]
        costo_unid = producto[1]
        importe_total = costo_unid * unidades
        
        print("\n+----------------------------------------+")
        print(f"| RESUMEN DE CUENTA                     |")
        print("+----------------------------------------+")
        print(f"| Producto: {nombre_prod}")
        print(f"| Cantidad: {unidades} unidad(es)")
        print(f"| Costo unitario: ${costo_unid:.2f}")
        print(f"| Importe neto: ${importe_total:.2f}")
        print("+----------------------------------------+\n")
    else:
        print("\n[!] Error: El código de producto ingresado no existe.\n")



# Operaciones de Mantenimiento (Solo Administrador)

def insertar_producto():
    print("\n[ NUEVO REGISTRO DE PLATILLO ]")
    txt_nombre = input("Nombre del alimento: ")
    try:
        val_precio = float(input("Precio base: "))
    except ValueError:
        print("\n[!] Error de formato en el precio.\n")
        return
        
    conexion = conectar_bd()
    if not conexion: return
    
    db_cursor = conexion.cursor()
    db_cursor.execute("INSERT INTO platillos (nombre, precio) VALUES (%s, %s)", (txt_nombre, val_precio))
    conexion.commit()
    
    print(f"\n>>> Éxito: Se añadió '{txt_nombre}' al catálogo.\n")
    db_cursor.close()
    conexion.close()

def modificar_precio():
    print("\n[ MODIFICACIÓN DE PRECIOS ]")
    try:
        codigo_item = int(input("Código (ID) del platillo: "))
        precio_nuevo = float(input("Precio actualizado: "))
    except ValueError:
        print("\n[!] Datos de entrada erróneos.\n")
        return
        
    conexion = conectar_bd()
    if not conexion: return
    
    db_cursor = conexion.cursor()
    db_cursor.execute("UPDATE platillos SET precio = %s WHERE id = %s", (precio_nuevo, codigo_item))
    conexion.commit()
    
    if db_cursor.rowcount == 0:
        print("\n[!] Alerta: No existe ningún registro con ese código.\n")
    else:
        print("\n>>> Éxito: El valor del precio fue actualizado.\n")
        
    db_cursor.close()
    conexion.close()

def remover_producto():
    print("\n[ BAJA DE PRODUCTOS ]")
    try:
        codigo_item = int(input("Código (ID) del platillo a retirar: "))
    except ValueError:
        print("\n[!] Código inválido.\n")
        return
        
    conexion = conectar_bd()
    if not conexion: return
    
    db_cursor = conexion.cursor()
    db_cursor.execute("DELETE FROM platillos WHERE id = %s", (codigo_item,))
    conexion.commit()
    
    if db_cursor.rowcount == 0:
        print("\n[!] Alerta: No se encontró la ID especificada.\n")
    else:
        print("\n>>> Éxito: El platillo fue removido del catálogo.\n")
        
    db_cursor.close()
    conexion.close()



# Controladores de Pantalla por Rol

def ejecutar_panel(rol):
    while True:
        print(f"[ PANEL DE CONTROL - {rol.upper()} ]")
        
        if rol == "administrador":
            print("  [1] Ver catálogo de platillos")
            print("  [2] Registrar nuevo platillo")
            print("  [3] Modificar precio de platillo")
            print("  [4] Dar de baja un platillo")
            print("  [5] Salir del programa")  # Modificado aquí
            
            sel = input("Selecciona una acción: ")
            if sel == "1": listar_productos()
            elif sel == "2": insertar_producto()
            elif sel == "3": modificar_precio()
            elif sel == "4": remover_producto()
            elif sel == "5": 
                print("\nTerminando procesos... Sistema cerrado.")
                break # Rompe el bucle y cierra la app por completo
            else: print("\n[!] Entrada no válida.\n")
            
        elif rol == "usuario":
            print("  [1] Consultar el menú del día")
            print("  [2] Generar una orden de compra")
            print("  [3] Salir del programa")  # Modificado aquí
            
            sel = input("Selecciona una acción: ")
            if sel == "1": listar_productos()
            elif sel == "2": registrar_pedido()
            elif sel == "3": 
                print("\nTerminando procesos... Sistema cerrado.")
                break # Rompe el bucle y cierra la app por completo
            else: print("\n[!] Entrada no válida.\n")