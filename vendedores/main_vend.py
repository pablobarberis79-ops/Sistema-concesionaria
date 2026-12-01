
from .manejo_vendedores import menu_vendedores
from utilidades import cargar_vendedores

def main_vend():
    vendedores = cargar_vendedores()
    
    menu_vendedores (vendedores)

if __name__=='__main__':   
    main_vend()
    