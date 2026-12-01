"""
Este módulo fue desarrollado por
BARBERIS Pablo Cesar
creado el 04/06/2026
última modificación 10/07/2026

"""

from .mensaje_menu import mensaje, console



def ingresar_entero (msj:str)->int: #función para validar el ingreso de un valor entero
    while True:
        valor = input (msj)
        
        if not valor:
            return
        
        try:
            return int(valor)
        except ValueError:
            mensaje ('Debe ingresar un numero. Inténtelo nuevamente', style = 'error')
        

def ingresar_float (msj:str)->float: #función para validar el ingreso de un valor flotante
    while True:
        try:
            return float(input (msj))
        except ValueError:
            mensaje ('Debe ingresar un numero. Inténtelo nuevamente', style = 'error')
            
def ingresar_year(msj: str) -> int: #función para validar el ingreso del año del auto
    from datetime import datetime
    año_actual = datetime.now().year

    while True:
        year = ingresar_entero(msj)
            
        if 1900 <= year <= año_actual:
            return year
        else:
            mensaje (f"Ingrese un año válido entre 1900 y {año_actual}", style = 'error')

def fecha(msj:str): 
    from datetime import datetime
    
    while True:
        fecha = input(msj)
        formato = '%d/%m/%Y'
    
        try:
            datetime.strptime(fecha, formato) #verificamos que la fecha ingresada tenga el formato correcto
            return fecha
        except ValueError:
            mensaje('La fecha es inválida o el formato es incorrecto.', style='error')

def confirmacion (msj:str, style=None): #función para confirmar entre si y no
    while True:
        
        if style:
            conf = console.input (f'[{style}] {msj} [/]').upper()
        else:
            conf = input (msj).upper()
    
        if conf in ['S', 'N']:
            return conf
        else:
            mensaje ('Debe elgir "S" o "N"', style = 'error')

def salir_prog ():
    conf = confirmacion ('Desea salir del programa? (S/N)', style = 'info')
    
    if conf == 'S':
        return True
    else:
        mensaje ('Operación cancelada', style = 'info')
        return False
    
def ingreso_email (msj:str):
    while True:
        email = input (msj).lower()
            
        if not email:
            return
        
        if '@' in email:
            return email
                        
        else:
            mensaje ('Debe ingresar un coreo electrónico válido', style='error')

def ingreso_letras (msj:str):
    while True:
        
        text = input (msj)
           
        if text.replace(" ", "").isalpha() and text.strip():
            return text
        else:
            mensaje ('Debe ingresar solo letras. Inténtelo nuevamente', style = 'error')
            
def ingreso_id (msj:str):
    while True:
        id_vent = input (msj).upper()
            
        if not id_vent:
            return
        
        if 'V-' in id_vent:
            return id_vent
                        
        else:
            mensaje ('Debe ingresar un "ID" válido (V-)', style='error')

def ingreso_id_res (msj:str):
    while True:
        id_res = input (msj).upper()
            
        if not id_res:
            return
        
        if 'R-' in id_res:
            return id_res
                        
        else:
            mensaje ('Debe ingresar un "ID" válido (R-)', style='error')
