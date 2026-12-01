from .constantes import ID_AUTO, ID_CLI, ID_VEND, FECHA, DEPOSIT, FECHA_LIM, ESTADO_RES
from .consultas import busqueda_id, menu_consulta_reservas
from clientes import cliente_asocia_venta

from utilidades import (ingresar_entero, ingresar_float, fecha, confirmacion,ingreso_id_res, guardar_reservas, mensaje, 
                        menu_entrada_reservas, menu_estado_reserva, menu_baja_reserva, menu_modifica_reserva, menu_modifica_var_res)

def menu_reservas(reservas):
    
    while True:
        menu_entrada_reservas()
        
        opcion = ingresar_entero('Elija una opcion: ')
        
        match opcion:
            case 1:
                alta_reserva(reservas)
            case 2:
                baja_reserva(reservas)
            case 3:               
                modifica_reserva(reservas)
            case 4:
                menu_consulta_reservas(reservas)
            case 5:
                concretar_reserva(reservas)
            case 0:
                break
            case _:
                mensaje('Opción no válida. Intente nuevamente', style='error')

def alta_reserva(reservas):
    from vendedores import vendedor_asocia_venta, reserva_vendedor
    from stock_autos import auto_reservado
    id_res = id_reservas(reservas)
    id_vendedor = vendedor_asocia_venta('Ingrese el número de DNI (sin puntos) del vendedor: ')
    if id_vendedor is None:
        return
    (id_vend, vendedor, vendedores) = id_vendedor
    id_cliente = cliente_asocia_venta('Ingrese el número de DNI (sin puntos) del cliente: ')
    if id_cliente is None:
        return
    (id_cli, cliente, clientes) = id_cliente
        
    id_auto = auto_reservado(id_res, id_cli, clientes, 'Ingrese la patente del vehículo a consultar: ')
    if id_auto is None:
        return
            
    fecha_reserva = fecha('Ingrese la fecha de la reserva (DD/MM/AAAA): ')
    monto_deposit = ingresar_float('Ingrese el monto de la seña: ')
    fecha_limite = fecha('Ingrese la fecha limite de la reserva (DD/MM/AAAA): ')
    estado_res = estado_reserva()
           
    reserva = {
        'Id': id_res,
        ID_AUTO: id_auto,
        ID_CLI: id_cli,
        ID_VEND: id_vend,
        FECHA: fecha_reserva,
        DEPOSIT: monto_deposit,
        FECHA_LIM: fecha_limite,
        ESTADO_RES: estado_res,
        }
    
    reservas.append(reserva)
    guardar_reservas(reservas)
    reserva_vendedor(id_res, id_vend, vendedores, tipo='reserva')

def id_reservas(reservas):
    if len(reservas) == 0:
        id_res = 1
    else:
        id_res = int(max(reserva['Id'].split('-') [1] for reserva in reservas)) +1
    return (f"R-{id_res:04d}")

def estado_reserva(): #función para elegir el estado del auto
    while True:
        menu_estado_reserva() # llama a la parte que muestra en pantalla
        
        opcion = ingresar_entero('Elija una opcion: ')
    
        match opcion:
            case 1:
                estado_res = 'ACTIVA'
                break
            case 2:
                estado_res = 'CONCRETADA'
                break
            case 3:
                estado_res = 'CANCELADA'
                break
            case _:
                mensaje('Opción no válida. Intente nuevamente', style='error')
    return estado_res

def baja_reserva(reservas):
    if len(reservas) == 0:
        mensaje ('No hay ventas registradas', style='error')
        return
    
    while True:
        menu_baja_reserva()
        
        opcion = ingresar_entero('Elija una opcion: ')    

        match opcion:
            case 1:
                baja_id(reservas)
            case 0:
                break
            case _:
                mensaje('Opción no válida. Intente nuevamente', style='error')

def baja_id(reservas):
    from stock_autos import auto_reserva_cancell
    from vendedores import reserva_vendedor_cancell
    id_res = ingreso_id_res('Ingrese el ID de la reserva a cancelar: ')
    
    if id_res is None:
        return
    
    reserva = busqueda_id(reservas, id_res)
        
    if reserva:
        conf = confirmacion('Está seguro que quiere cancelar la reserva? (S/N)', style='info')

        if conf == 'N':
            mensaje('Operación cancelada', style='info')
            return
        
        else:
            reserva[ESTADO_RES] = "CANCELADA"            
            auto_reserva_cancell(id_res, reservas)
            reserva_vendedor_cancell(id_res, reservas)
            guardar_reservas(reservas)
            mensaje('Reserva cancelada', style='ok')
            
    else:
        mensaje('No se encontró la venta', style='error')

def modifica_reserva(reservas):
    while True:
        menu_modifica_reserva()
        
        opcion = ingresar_entero('Elija una opcion: ')
    
        match opcion:
            case 1:
                id_res = ingreso_id_res('Ingrese el ID de la reserva a modificar: ')
                reserva = busqueda_id(reservas, id_res)
                modifica_var_res(reservas, reserva)
                
            case 0:
                break
            case _:
                mensaje('Opción no válida. Intente nuevamente', style='error')
    return

def modifica_var_res(reservas, reserva):
    if reserva:
            if reserva[ESTADO_RES]=="CANCELADA":
                mensaje('No se puede modificar una reserva "CANCELADA"', style='error')
                return
            else:
                mensaje('reserva encontrada', style='info')
                while True:
                    menu_modifica_var_res()
        
                    opcion = ingresar_entero('Elija una opcion: ')
        
                    match opcion:
                        case 1:
                            reserva[ESTADO_RES] = estado_reserva()
                            cambio = True
                        case 2:
                            reserva[DEPOSIT] = ingresar_float('Ingrese el nuevo monto de la seña: ')
                            cambio = True
                        case 3:
                            reserva[FECHA_LIM] = fecha('Ingrese la nueva fecha limite de la reserva (DD/MM/AAAA): ')
                            cambio = True
                        case 0:
                            break
                        case _:
                            mensaje('Opción no válida. Intente nuevamente', style='error')
                    
                    if cambio:
                        mensaje('Modificación realizada', style='ok')
                        guardar_reservas(reservas)
                        return
    else:
        mensaje('No se encontró la reserva', style='error')

def concretar_reserva(reservas):
    from ventas import reserva_a_venta
    id_res = ingreso_id_res('Ingrese el ID de la reserva a concretar: ')
        
    if id_res is None:
        return
        
    reserva = busqueda_id(reservas, id_res)
            
    if reserva:
        conf = confirmacion('Está seguro que quiere concretar la reserva? (S/N)', style='info')
    
        if conf == 'N':
            mensaje('Operación cancelada', style='info')
            return
            
        else:
            reserva_a_venta(reserva, reservas)
