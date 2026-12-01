
from .constantes import (DNI, NOMBRE, APELLIDO, TELEFONO, EMAIL, PORCENTAJE, FECHA_INGRESO, 
                         ESTADO, VENTAS, COMISIONES)
from .consulta import busqueda_dni, menu_consulta_vendedores
from utilidades import (ingresar_entero, ingresar_float, fecha, ingreso_letras, ingreso_email, confirmacion,
                        guardar_vendedores, mensaje, menu_entrada_vendedores, menu_estado_vendedor, menu_baja_vendedor,
                        menu_modifica_vendedor, menu_modifica_var_vendedor)

def menu_vendedores(vendedores):
    
    while True:
        menu_entrada_vendedores()
        
        opcion = ingresar_entero('Elija una opcion: ')
        
        match opcion:
            case 1:
                alta_vendedor(vendedores)
            case 2:
                baja_vendedor(vendedores)
            case 3:
                modifica_vendedor(vendedores)
            case 4:
                menu_consulta_vendedores(vendedores)
            case 0:
                break
            case _:
                mensaje('Opción no válida. Intente nuevamente', style='error')

def alta_vendedor(vendedores):
    id_vend = id_vendedor(vendedores)
    dni = ingreso_dni(vendedores, 'Ingrese el número de DNI (sin puntos) del vendedor: ')
    if dni == None:
        return
        
    nombre = ingreso_letras('Ingrese el nombre del vendedor: ').upper()
    apellido = ingreso_letras('Ingrese el apellido del vendedor: ').upper()
    tel = ingresar_entero('Ingrese el número de teléfono: ')
    email = ingreso_email('Ingrese el correo electrónico: ')
    porcentaje = ingresar_entero('Ingrese el porcentaje: ')
    fecha_ingreso = fecha('Ingrese la fecha de ingreso del vendedor (DD/MM/AAAA): ')
    estado = estado_vendedor()
    ventas = []
    comisiones = 0
    
    vendedor = {
        'Id': (f"VD-{id_vend:04d}"),
        DNI: dni,
        NOMBRE: nombre,
        APELLIDO: apellido,
        TELEFONO: tel,
        EMAIL: email,
        PORCENTAJE: porcentaje,
        FECHA_INGRESO: fecha_ingreso,
        ESTADO: estado,
        VENTAS: ventas,
        COMISIONES: comisiones
    }
    
    vendedores.append(vendedor)
    guardar_vendedores(vendedores)

def id_vendedor(vendedores):
    if len(vendedores) == 0:
        id_vend = 1
    else:
        id_vend = int(max(vendedor['Id'].split('-') [1] for vendedor in vendedores)) +1
    return id_vend

def ingreso_dni(vendedores, msj:str):
    while True:
        dni= ingresar_entero(msj)
        
        if busqueda_dni(vendedores, dni):
            mensaje('El número de DNI ya existe, ingrese uno diferente', style='error')
        else:
            return dni

def estado_vendedor(): #función para elegir el estado del vendedor
    while True:
        menu_estado_vendedor() # llama a la parte que muestra en pantalla
        
        opcion = ingresar_entero('Elija una opcion: ')
    
        match opcion:
            case 1:
                estado = 'ACTIVO'
                break
            case 2:
                estado = 'INACTIVO'
                break            
            case _:
                mensaje('Opción no válida. Intente nuevamente', style='error')
    return estado

def baja_vendedor(vendedores):
    if len(vendedores) == 0:
        mensaje ('No hay vendedores registrados', style='error')
        return
    
    while True:
        menu_baja_vendedor()
        
        opcion = ingresar_entero('Elija una opcion: ')    

        match opcion:
            case 1:
                baja_dni(vendedores)
            case 2:
                baja_nombre_apellido(vendedores)
            case 0:
                break
            case _:
                mensaje('Opción no válida. Intente nuevamente', style='error')

def baja_dni(vendedores):
    dni = ingresar_entero('Ingrese el DNI (sin puntos) del vendedor a dar de baja: ')
    
    vendedor = busqueda_dni(vendedores, dni)
    
    if vendedor:
        conf = confirmacion('Está seguro que quiere eliminar el vendedor? (S/N)', style='info')

        if conf == 'N':
            mensaje('Operación cancelada', style='info')
            return
        
        else:
            vendedores.remove(vendedor)
            guardar_vendedores(vendedores)
            mensaje('vendedor eliminado', style='ok')
            
    else:
        mensaje('No se encontró al vendedor', style='error')

def baja_nombre_apellido(vendedores):
    nombre = input('Ingrese el nombre del vendedor: ').upper()
    apellido = input('Ingrese el apellido del vendedor: ').upper()
    
    for vendedor in vendedores:
        if nombre == vendedor[NOMBRE] and apellido == vendedor[APELLIDO]:
            conf = confirmacion('Está seguro que quiere eliminar el vendedor? (S/N)', style='info')
            
            if conf == 'N':
                mensaje('Operación cancelada', style='info')
                return
            
            else:
                vendedores.remove(vendedor)
                guardar_vendedores(vendedores)
                mensaje('vendedor eliminado', style='ok')
                return
            
    mensaje('No se encontró al vendedor con ese nombre y apellido', style='error')

def modifica_vendedor(vendedores):
     while True:
        menu_modifica_vendedor() # llama a la parte que muestra en pantalla
        
        opcion = ingresar_entero('Elija una opcion: ')
        
        match opcion:
            case 1:
                dni = ingresar_entero('Ingrese el DNI del vendedor a modificar: ')
                vendedor = busqueda_dni(vendedores, dni)
                
                if vendedor:
                    mensaje('vendedor encontrado', style='info')
                    if modifica_variable_vendedor(vendedores, vendedor):
                       guardar_vendedores(vendedores)
                else:
                    mensaje('No se encontró el vendedor', style='info')
            case 0:
                break
            case _:
                mensaje('Opción no válida. Intente nuevamente', style='error')
                
                
def modifica_variable_vendedor(vendedores, vendedor):
    while True:
        menu_modifica_var_vendedor()
        
        opcion = ingresar_entero('Elija una opcion: ')
        
        match opcion:
            case 1:
                cambio_dni(vendedores, vendedor)
                cambio = True
            case 2:
                vendedor[NOMBRE] = ingreso_letras('Ingrese el nombre del vendedor: ').capitalize()
                cambio = True
            case 3:
                vendedor[APELLIDO] = ingreso_letras('Ingrese el nombre del vendedor: ').capitalize()
                cambio = True
            case 4:
                vendedor[TELEFONO] = ingresar_entero('Ingrese el número de teléfono: ')
                cambio = True
            case 5:
                vendedor[EMAIL] = ingreso_email('Ingrese el correo electrónico: ')
                cambio = True
            case 6:
                vendedor[PORCENTAJE] = ingresar_entero('Ingrese el porcentaje: ')
                cambio = True
            case 7:
                vendedor[FECHA_INGRESO] = fecha('Ingrese la fecha de ingreso del vendedor (DD/MM/AAAA): ')
                cambio = True
            case 8:
                vendedor[ESTADO] = estado_vendedor()
                cambio = True
            case 0:
                break
            case _:
                mensaje('Opción no válida. Intente nuevamente', style='error')
                
        if cambio:
            mensaje('Modificación realizada', style='ok')
            guardar_vendedores(vendedores)

def cambio_dni (vendedores, vendedor):
    while True:
        nuevo_dni = ingresar_entero ('Ingrese el nuevo número de DNI (sin puntos) del vendedor: ')
        
        if busqueda_dni (vendedores, nuevo_dni):
            mensaje('El número de DNI ya existe, ingrese uno diferente', style='error')
        
        else:
            vendedor[DNI] = nuevo_dni
            return
    return