"""
Este módulo fue desarrollado por
BARBERIS Pablo Cesar
creado el 06/06/2026
última modificación 23/07/2026

"""

from .consulta import busqueda_patente
from utilidades import cargar_stock, guardar_stock, cargar_clientes, guardar_clientes, mensaje
from clientes import COMPRA_RESERVA
from .constantes import ESTADO
from ventas.constantes import ID_AUTO, ID_CLI

def auto_vendido (id_vent, id_cli, clientes, msj:str): #función para cambiar el estado del auto a vendido
    
    stock_autos= cargar_stock()
    
    patente = input (msj).upper ()
    auto = busqueda_patente (stock_autos, patente)
    
    if auto:
        id_auto = auto['Id']
                      
        if not verifica_estado_auto(id_cli, clientes, auto, patente):
            return 
                
        else:    
            marcar_vendido(auto)
            auto_cliente (id_vent, id_cli, clientes, id_auto, tipo='venta')
        
        guardar_stock(stock_autos)
        mensaje(f'Venta realizada. Número Interno del auto: {id_auto}')
    else:
        mensaje('No se encontro vehículo', style='error')
    return id_auto


def marcar_vendido (auto):
    auto[ESTADO] = 'VENDIDO'

def auto_reservado (id_res, id_cli, clientes, msj:str): #función para cambiar el estado del auto a reservado
    stock_autos= cargar_stock()
    patente = input (msj).upper()
    auto = busqueda_patente (stock_autos, patente)
    
    if auto:
        id_auto = auto['Id']
        
        if not verifica_estado_auto(id_cli, clientes, auto, patente):
            return 
                        
        else:        
            marcar_reservado(auto)
            auto_cliente (id_res, id_cli, clientes, id_auto, tipo='reserva')
        
        guardar_stock(stock_autos)
        mensaje(f'Reserva realizada. Número Interno del auto: {id_auto}')
    else:
        mensaje('No se encontro vehículo', style='error')
    return id_auto

def marcar_reservado(auto):
    auto[ESTADO] = 'RESERVADO'
    
def auto_cliente (id_oper, id_cli, clientes, id_auto, tipo='venta'): #función para asociar el auto al cliente
    
    for cliente in clientes:
        if id_cli == cliente['Id']:
            cliente[COMPRA_RESERVA].append({f'Id {tipo}':id_oper, 'Id auto':id_auto})
            guardar_clientes(clientes)

def verifica_estado_auto(id_cli, clientes, auto, patente):
    
    if auto[ESTADO] == 'VENDIDO':
        mensaje(f'El vehículo {patente} seleccionado resulta {auto[ESTADO]}')
        return False
    elif auto[ESTADO] == 'RESERVADO':
    
        for cliente in clientes:
            if id_cli == cliente['Id']:
                reserva_cliente= any(item ['Id auto'] == auto['Id'] for item in cliente[COMPRA_RESERVA])
                if reserva_cliente:
                    return True
                break
        
        mensaje(f'El vehículo {patente} seleccionado resulta {auto[ESTADO]}', style='error')
        return False
    else:
        return True

def auto_vent_cancell(id_vent, ventas):
    
    stock_autos = cargar_stock()
    clientes = cargar_clientes()
    encontrada = []
    
    for venta in ventas:
        if id_vent == venta['Id']:
            encontrada.append(venta)
            
    for auto in stock_autos:
        if auto['Id'] == encontrada[0][ID_AUTO]:
            auto[ESTADO] = "DISPONIBLE"
    
    for cliente in clientes:
        if cliente['Id'] == encontrada[0][ID_CLI]:
            cliente[COMPRA_RESERVA] = [c for c in cliente[COMPRA_RESERVA] if c['Id venta'] != id_vent]
    
    guardar_stock(stock_autos)
    guardar_clientes(clientes)

def auto_reserva_cancell(id_res, reservas):
    
    stock_autos = cargar_stock()
    clientes = cargar_clientes()
    encontrada = []
    
    for reserva in reservas:
        if id_res == reserva['Id']:
            encontrada.append(reserva)
            
    for auto in stock_autos:
        if auto['Id'] == encontrada[0][ID_AUTO]:
            auto[ESTADO] = "DISPONIBLE"
    
    for cliente in clientes:
        if cliente['Id'] == encontrada[0][ID_CLI]:
            cliente[COMPRA_RESERVA] = [c for c in cliente[COMPRA_RESERVA] if c.get('Id reserva') != id_res]
    
    guardar_stock(stock_autos)
    guardar_clientes(clientes)

def buscar_id_auto(msj:str):
    stock_autos = cargar_stock()
    patente = input (msj).upper()
    auto = busqueda_patente (stock_autos, patente)
        
    if auto:
        id_auto = auto['Id']
        return id_auto
    else:
        mensaje('No se encontro vehículo', style='error')
        return

def auto_res_vent (id_vent, id_cli, id_auto):
    stock_autos = cargar_stock()
    clientes = cargar_clientes()

    for auto in stock_autos:
        if id_auto == auto['Id']:
            marcar_vendido(auto)
            auto_cliente (id_vent, id_cli, clientes, id_auto, tipo='venta')
    
    guardar_stock(stock_autos)
    mensaje(f'Venta realizada.')