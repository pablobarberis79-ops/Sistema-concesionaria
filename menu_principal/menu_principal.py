"""
Este módulo fue desarrollado por
BARBERIS Pablo Cesar
creado el 12/06/2026
última modificación 23/07/2026

"""

from stock_autos import main as stock
from clientes import main_cli
from utilidades import ingresar_entero, salir_prog, mensaje, menu_entrada
from vendedores import main_vend
from ventas import main_venta
from reservas import main_reserva

def menu_principal():
    
    while True:
        menu_entrada()
        
        opcion = ingresar_entero('Elija una opcion: ')
        
        match opcion:
            case 1:
                stock()
            case 2:
                main_cli()
            case 3:
                main_venta()
            case 4:
                main_reserva()
            case 5:
                main_vend()
            case 0:
                if salir_prog ():
                    mensaje ('Hasta luego', style= 'info')
                    break
            case _:
                mensaje ('Opción no válida. Intente nuevamente', style= 'error')
    
