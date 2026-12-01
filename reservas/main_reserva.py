
from .manejo_reservas import menu_reservas
from utilidades import cargar_reservas

def main_reserva():
    reservas = cargar_reservas()
    
    menu_reservas (reservas)

if __name__=='__main__':   
    main_reserva()
    