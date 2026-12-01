from .constantes import ESTADO_RES


from utilidades import guardar_reservas, mensaje

def baja_res_vent(id_res, reservas, reserva):
    from stock_autos import auto_reserva_cancell
    from vendedores import reserva_vendedor_cancell
            
    reserva[ESTADO_RES] = "CONCRETADA"            
    auto_reserva_cancell(id_res, reservas)
    reserva_vendedor_cancell(id_res, reservas)
    guardar_reservas(reservas)
    mensaje('Reserva contretada', style='ok')