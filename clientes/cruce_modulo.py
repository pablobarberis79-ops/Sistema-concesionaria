
#from .constantes import COMPRA_RESERVA
from .consulta import busqueda_dni
from utilidades import ingresar_entero, cargar_clientes, guardar_clientes, mensaje

def cliente_asocia_venta(msj:str): #función para cambiar el estado del auto a vendido
    
    clientes = cargar_clientes()
    dni = ingresar_entero(msj)
    cliente = busqueda_dni(clientes, dni)
    
    if cliente:
        id_cli = cliente['Id']
        
        mensaje (f'Cliente encontrado. Número Interno del cliente: {id_cli}')
    else:
        mensaje ('No se encontro el cliente')
        return
    
    return id_cli, cliente, clientes

def busqueda_id_cli(msj:str):
    clientes = cargar_clientes()
    dni = ingresar_entero(msj)
    cliente = busqueda_dni(clientes, dni)
        
    if cliente:
        id_cli = cliente['Id']
        return id_cli           
    
    else:
        mensaje ('No se encontro el cliente')
        return
        
