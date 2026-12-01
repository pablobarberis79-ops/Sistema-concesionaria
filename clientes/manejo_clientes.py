
from .constantes import DNI, NOMBRE, APELLIDO, TELEFONO, EMAIL, LOCALIDAD, BUSQUEDA, COMPRA_RESERVA
from .consulta import busqueda_dni, menu_consulta_cli
from utilidades import (ingresar_entero, confirmacion, ingreso_letras, guardar_clientes, mensaje, 
                        menu_entrada_clientes, ingreso_email, menu_baja_cliente, menu_modifica_cliente,
                        menu_modifica_var_cliente)



def menu_clientes(clientes):
    
    while True:
        menu_entrada_clientes()
        
        opcion = ingresar_entero('Elija una opcion: ')
        
        match opcion:
            case 1:
                alta_cliente(clientes)
            case 2:
                baja_cliente(clientes)
            case 3:
                modifica_cliente(clientes)
            case 4:
                menu_consulta_cli(clientes)
            case 0:
                break
            case _:
                mensaje('Opción no válida. Intente nuevamente', style='error')

def alta_cliente(clientes):
    id_cli = id_cliente(clientes)
    dni = ingreso_dni(clientes, 'Ingrese el número de DNI (sin puntos) del cliente: ')
    if dni == None:
        return
        
    nombre = ingreso_letras('Ingrese el nombre del cliente: ').upper()
    apellido = ingreso_letras('Ingrese el apellido del cliente: ').upper()
    tel = ingresar_entero('Ingrese el número de teléfono: ')
    email = ingreso_email('Ingrese el correo electrónico: ')
    localidad = input('Ingrese la localidad de residencia: ').upper()
    busqueda = input('Que vehículo está buscando?: ')
    compra_rese = []
    
    cliente = {
        'Id': (f"C-{id_cli:04d}"),
        DNI: dni,
        NOMBRE: nombre,
        APELLIDO: apellido,
        TELEFONO: tel,
        EMAIL: email,
        LOCALIDAD: localidad,
        BUSQUEDA: busqueda,
        COMPRA_RESERVA: compra_rese
    }
    
    clientes.append(cliente)
    guardar_clientes(clientes)

def id_cliente(clientes):
    if len(clientes) == 0:
        id_cli = 1
    else:
        id_cli = int(max(cliente['Id'].split('-') [1] for cliente in clientes)) +1
    return id_cli

def ingreso_dni(clientes, msj:str):
    while True:
        dni= ingresar_entero(msj)
        
        if busqueda_dni(clientes, dni):
            mensaje('El número de DNI ya existe, ingrese uno diferente', style='error')
        else:
            return dni

def baja_cliente(clientes):
    if len(clientes) == 0:
        mensaje ('No hay clientes registrados', style='error')
        return
    
    while True:
        menu_baja_cliente()
        
        opcion = ingresar_entero('Elija una opcion: ')    

        match opcion:
            case 1:
                baja_dni(clientes)
            case 2:
                baja_nombre_apellido(clientes)
            case 0:
                break
            case _:
                mensaje('Opción no válida. Intente nuevamente', style='error')

def baja_dni(clientes):
    dni = ingresar_entero('Ingrese el DNI (sin puntos) del cliente a dar de baja: ')
    
    cliente = busqueda_dni(clientes, dni)
    
    if cliente:
        conf = confirmacion('Está seguro que quiere eliminar el cliente? (S/N)', style='info')

        if conf == 'N':
            mensaje('Operación cancelada', style='info')
            return
        
        else:
            clientes.remove(cliente)
            guardar_clientes(clientes)
            mensaje('Cliente eliminado', style='ok')
            
    else:
        mensaje('No se encontró al cliente', style='error')

def baja_nombre_apellido(clientes):
    nombre = input('Ingrese el nombre del cliente: ').upper()
    apellido = input('Ingrese el apellido del cliente: ').upper()
    
    for cliente in clientes:
        if nombre == cliente[NOMBRE] and apellido == cliente[APELLIDO]:
            conf = confirmacion('Está seguro que quiere eliminar el cliente? (S/N)', style='info')
            
            if conf == 'N':
                mensaje('Operación cancelada', style='info')
                return
            
            else:
                clientes.remove(cliente)
                guardar_clientes(clientes)
                mensaje('Cliente eliminado', style='ok')
                return
            
    mensaje('No se encontró al cliente con ese nombre y apellido', style='error')

def modifica_cliente(clientes):
     while True:
        menu_modifica_cliente() # llama a la parte que muestra en pantalla
        
        opcion = ingresar_entero('Elija una opcion: ')
        
        match opcion:
            case 1:
                dni = ingresar_entero('Ingrese el DNI del cliente a modificar: ')
                cliente = busqueda_dni(clientes, dni)
                
                if cliente:
                    mensaje('Cliente encontrado', style='info')
                    if modifica_variable_cliente(clientes, cliente):
                       guardar_clientes(clientes)
                else:
                    mensaje('No se encontró el cliente', style='info')
            case 0:
                break
            case _:
                mensaje('Opción no válida. Intente nuevamente', style='error')
                
                
def modifica_variable_cliente(clientes, cliente):
    while True:
        menu_modifica_var_cliente()
        
        opcion = ingresar_entero('Elija una opcion: ')
        
        match opcion:
            case 1:
                cambio_dni(clientes, cliente)
                cambio = True
            case 2:
                cliente[NOMBRE] = ingreso_letras('Ingrese el nombre del cliente: ').capitalize()
                cambio = True
            case 3:
                cliente[APELLIDO] = ingreso_letras('Ingrese el nombre del cliente: ').capitalize()
                cambio = True
            case 4:
                cliente[TELEFONO] = ingresar_entero('Ingrese el número de teléfono: ')
                cambio = True
            case 5:
                cliente[EMAIL] = ingreso_email('Ingrese el correo electrónico: ')
                cambio = True
            case 6:
                cliente[LOCALIDAD] = input('Ingrese la localidad de residencia: ').capitalize()
                cambio = True
            case 7:
                cliente[BUSQUEDA] = input('Que vehículo está buscando?: ')
                cambio = True
            case 0:
                break
            case _:
                mensaje('Opción no válida. Intente nuevamente', style='error')
                
        if cambio:
            mensaje('Modificación realizada', style='ok')
            guardar_clientes(clientes)

def cambio_dni (clientes, cliente):
    while True:
        nuevo_dni = ingresar_entero ('Ingrese el nuevo número de DNI (sin puntos) del cliente: ')
        
        if busqueda_dni (clientes, nuevo_dni):
            mensaje('El número de DNI ya existe, ingrese uno diferente', style='error')
        
        else:
            cliente[DNI] = nuevo_dni
            return
    return


