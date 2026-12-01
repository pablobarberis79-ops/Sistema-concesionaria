
from .constantes import VENTAS, COMISIONES, PORCENTAJE
from .consulta import busqueda_dni
from utilidades import ingresar_entero, cargar_vendedores, guardar_vendedores, mensaje
from ventas.constantes import ID_VEND
from reservas.constantes import ID_VEND as ID_VEND_RES

def vendedor_asocia_venta(msj:str): #función para cambiar el estado del auto a vendido
    
    vendedores = cargar_vendedores()
    dni = ingresar_entero(msj)
    vendedor = busqueda_dni(vendedores, dni)
    
    if vendedor:
        id_vend = vendedor['Id']
        
        mensaje (f'Vendedor encontrado. Número Interno del vendedor: {id_vend}')
    else:
        mensaje ('No se encontro el vendedor')
        return
    
    return id_vend, vendedor, vendedores

def venta_vendedor (id_oper, id_vend, vendedores, precio_final, tipo='venta'): 
    
    for vendedor in vendedores:
                
        if id_vend == vendedor['Id']:
            comision = precio_final * vendedor[PORCENTAJE]/100
            comision_total = vendedor[COMISIONES] + comision
            vendedor[VENTAS].append({f'Id {tipo}':id_oper, 'Comision': comision})
            vendedor[COMISIONES] = comision_total
            guardar_vendedores(vendedores)

def venta_vendedor_cancell(id_vent, ventas):
    vendedores = cargar_vendedores()
    encontrada = []
    
    for venta in ventas:
        if id_vent == venta['Id']:
            encontrada.append(venta)
    
    for vendedor in vendedores:
        if vendedor['Id'] == encontrada[0][ID_VEND]:
            comision_cancell = 0
            for v in vendedor[VENTAS]:
                if v['Id venta'] == id_vent:
                    comision_cancell = v['Comision']
                    break
                
            vendedor[VENTAS] = [v for v in vendedor[VENTAS] if v['Id venta'] != id_vent]
            vendedor[COMISIONES] -= comision_cancell
            
    guardar_vendedores (vendedores)

def busqueda_id_vend(msj:str):
    vendedores = cargar_vendedores()
    dni = ingresar_entero(msj)
    vendedor = busqueda_dni(vendedores, dni)
        
    if vendedor:
        id_vend = vendedor['Id']
        return id_vend           
    
    else:
        mensaje ('No se encontro el vendedor')
        return

def reserva_vendedor (id_oper, id_vend, vendedores, tipo='reserva'): 
    
    for vendedor in vendedores:
                
        if id_vend == vendedor['Id']:
            vendedor[VENTAS].append({f'Id {tipo}':id_oper, 'Comision': 0})
            
            guardar_vendedores(vendedores)

def reserva_vendedor_cancell(id_res, reservas):
    vendedores = cargar_vendedores()
    encontrada = []
    
    for reserva in reservas:
        if id_res == reserva['Id']:
            encontrada.append(reserva)
    
    for vendedor in vendedores:
        if vendedor['Id'] == encontrada[0][ID_VEND_RES]:              
            vendedor[VENTAS] = [v for v in vendedor[VENTAS] if v.get('Id reserva') != id_res]
            
    guardar_vendedores (vendedores)

