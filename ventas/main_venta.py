
from .manejo_ventas import menu_ventas
from utilidades import cargar_ventas

def main_venta():
    ventas = cargar_ventas()
    
    menu_ventas (ventas)

if __name__=='__main__':   
    main_venta()
    