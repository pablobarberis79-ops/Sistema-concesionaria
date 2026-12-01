from reservas.constantes import (ID_AUTO as ID_A, ID_CLI as ID_C, ID_VEND as ID_V, DEPOSIT)

from .constantes import ID_AUTO, ID_CLI, ID_VEND, FECHA, PRECIO, FORMA, ESTADO, ESTADO_VENT
from utilidades import cargar_ventas, ingresar_float, fecha, guardar_ventas, cargar_vendedores


def reserva_a_venta(reserva, reservas):
    from .manejo_ventas import id_ventas, forma_pago, estado_venta, venta_vendedor
    from stock_autos import auto_res_vent
    from reservas import baja_res_vent
    
    ventas = cargar_ventas()
    vendedores = cargar_vendedores()
    
    id_res = reserva['Id']
    
    id_vent = id_ventas(ventas)
    id_vend = reserva[ID_V]
    id_cli = reserva[ID_C]
    id_auto = reserva[ID_A]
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
    baja_res_vent(id_res, reservas, reserva)
    auto_res_vent(id_vent, id_cli, id_auto)
    venta_vendedor(id_vent, id_vend, vendedores, precio_final, tipo='venta')
    
    