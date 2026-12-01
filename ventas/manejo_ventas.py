
from .constantes import ID_AUTO, ID_CLI, ID_VEND, FECHA, PRECIO, FORMA, ESTADO, ESTADO_VENT
from .consulta import busqueda_id, menu_consulta_ventas
from vendedores import vendedor_asocia_venta, venta_vendedor, venta_vendedor_cancell
from clientes import cliente_asocia_venta

from utilidades import (ingresar_entero, ingresar_float, ingreso_id, fecha, confirmacion, guardar_ventas, mensaje, 
                        menu_entrada_ventas, menu_estado_venta, menu_forma_pago, menu_baja_venta, menu_modifica_venta)

def menu_ventas(ventas):
    
    while True:
        menu_entrada_ventas()
        
        opcion = ingresar_entero('Elija una opcion: ')
        
        match opcion:
            case 1:
                alta_venta(ventas)
            case 2:
                baja_venta(ventas)
            case 3:               
                modifica_venta(ventas)
            case 4:
                menu_consulta_ventas(ventas)
            case 0:
                break
            case _:
                mensaje('Opción no válida. Intente nuevamente', style='error')

def alta_venta(ventas):
    from stock_autos import auto_vendido
    id_vent = id_ventas(ventas)
    id_vendedor = vendedor_asocia_venta('Ingrese el número de DNI (sin puntos) del vendedor: ')
    if id_vendedor is None:
        return
    (id_vend, vendedor, vendedores) = id_vendedor
    id_cliente = cliente_asocia_venta('Ingrese el número de DNI (sin puntos) del cliente: ')
    if id_cliente is None:
        return
    (id_cli, cliente, clientes) = id_cliente
        
    id_auto = auto_vendido(id_vent, id_cli, clientes, 'Ingrese la patente del vehículo a consultar: ')
    if id_auto is None:
        return
            
    fecha_venta = fecha('Ingrese la fecha de la venta (DD/MM/AAAA): ')
    precio_final = ingresar_float('Ingrese el precio final de venta: ')
    pago = forma_pago()
    estado_pago = estado_venta()
    estado = "ACTIVA"
   
    
    venta = {
        'Id': id_vent,
        ESTADO_VENT: estado,
        ID_AUTO: id_auto,
        ID_CLI: id_cli,
        ID_VEND: id_vend,
        FECHA: fecha_venta,
        PRECIO: precio_final,
        FORMA: pago,
        ESTADO: estado_pago,
        }
    
    ventas.append(venta)
    guardar_ventas(ventas)
    venta_vendedor(id_vent, id_vend, vendedores, precio_final, tipo='venta')

def id_ventas(ventas):
    if len(ventas) == 0:
        id_vent = 1
    else:
        id_vent = int(max(venta['Id'].split('-') [1] for venta in ventas)) +1
    return (f"V-{id_vent:04d}")

def estado_venta(): #función para elegir el estado del auto
    while True:
        menu_estado_venta() # llama a la parte que muestra en pantalla
        
        opcion = ingresar_entero('Elija una opcion: ')
    
        match opcion:
            case 1:
                estado = 'COBRADO'
                break
            case 2:
                estado = 'PENDIENTE'
                break
            case 3:
                estado = 'EN CUOTAS'
                break
            case _:
                mensaje('Opción no válida. Intente nuevamente', style='error')
    return estado

def forma_pago(): #función para elegir el estado del auto
    while True:
        menu_forma_pago() # llama a la parte que muestra en pantalla
        
        opcion = ingresar_entero('Elija una opcion: ')
    
        match opcion:
            case 1:
                estado = 'CONTADO'
                break
            case 2:
                estado = 'FINANCIADO'
                break
            case 3:
                estado = 'EN PARTE DE PAGO CON VEHÍCULO'
                break
            case _:
                mensaje('Opción no válida. Intente nuevamente', style='error')
    return estado

def baja_venta(ventas):
    if len(ventas) == 0:
        mensaje ('No hay ventas registradas', style='error')
        return
    
    while True:
        menu_baja_venta()
        
        opcion = ingresar_entero('Elija una opcion: ')    

        match opcion:
            case 1:
                baja_id(ventas)
            case 0:
                break
            case _:
                mensaje('Opción no válida. Intente nuevamente', style='error')

def baja_id(ventas):
    from stock_autos import auto_vent_cancell
    id_vent = ingreso_id('Ingrese el ID de la venta a cancelar: ')
    
    if id_vent is None:
        return
    
    venta = busqueda_id(ventas, id_vent)
    
    
    if venta:
        conf = confirmacion('Está seguro que quiere cancelar la venta? (S/N)', style='info')

        if conf == 'N':
            mensaje('Operación cancelada', style='info')
            return
        
        else:
            venta[ESTADO_VENT] = "CANCELADA"            
            auto_vent_cancell(id_vent, ventas)
            venta_vendedor_cancell(id_vent, ventas)
            guardar_ventas(ventas)
            mensaje('Venta cancelada', style='ok')
            
    else:
        mensaje('No se encontró la venta', style='error')

def modifica_venta(ventas):
    while True:
        menu_modifica_venta()
        
        opcion = ingresar_entero('Elija una opcion: ')
    
        match opcion:
            case 1:
                id_vent = ingreso_id('Ingrese el ID de la venta a modificar: ')
                venta = busqueda_id(ventas, id_vent)
                modifica_estado_vent(ventas, venta)
                
            case 0:
                break
            case _:
                mensaje('Opción no válida. Intente nuevamente', style='error')
    return

def modifica_estado_vent(ventas, venta):
    if venta:
        if venta[ESTADO_VENT]=="CANCELADA":
            mensaje('No se puede modificar una venta "CANCELADA"', style='error')
            return
        else:
            mensaje('venta encontrada', style='info')
            venta[ESTADO] = estado_venta()
            guardar_ventas(ventas)
    else:
        mensaje('No se encontró la venta', style='error')
