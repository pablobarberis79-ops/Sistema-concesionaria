
from .manejo_clientes import menu_clientes
from utilidades import cargar_clientes

def main_cli():
    clientes = cargar_clientes()
    
    menu_clientes (clientes)

if __name__=='__main__':   
    main_cli()
    