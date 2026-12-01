"""
Este módulo fue desarrollado por
BARBERIS Pablo Cesar
creado el 04/06/2026
última modificación 10/07/2026

"""
#importación de constantes y funciones
from .constantes import PATENTE, MARCA, MODELO, YEAR, KILOMETROS, PRECIO, ESTADO, FECHA
from utilidades import (ingresar_entero, ingresar_float, ingresar_year, fecha, 
                        confirmacion, mensaje, menu_entrada_stock, menu_estado_vehiculo, 
                        menu_baja, menu_modifica_auto, menu_modifica_variable, guardar_stock, console)

from .consulta import menu_consulta, busqueda_patente



def menu_stock(stock_autos): # Menú principal del módulo stock
    
    while True:
        menu_entrada_stock() # llama a la parte que muestra en pantalla
        
        opcion = ingresar_entero('Elija una opcion: ')
        
        match opcion:
            case 1:
                ingreso_auto(stock_autos)
            case 2:
                menu_baja_auto(stock_autos)
            case 3:
                modifica_auto(stock_autos)
            case 4:
                menu_consulta(stock_autos)
            case 0:
                #if salir_prog ():
                break
            case _:
                mensaje('Opción no válida. Intente nuevamente', style='error')



def ingreso_auto(stock_autos): # función para ingresar un auto
    id_auto = id_vehiculo(stock_autos)
    patente = ingreso_patente(stock_autos, 'Ingrese la patente del vehículo: ')
    marca = input('Ingrese la marca del vehículo: ').upper()
    modelo = input('Ingrese el modelo del vehículo: ').upper()
    year = ingresar_year('Ingrese el año del vehículo: ')
    kilometros = ingresar_entero('Ingrese el kilometraje del vehículo: ')
    precio = ingresar_float('Ingrese el precio del vehículo: ')
    estado = estado_vehiculo()
    fecha_ingreso = fecha('Ingrese la fecha de ingreso del vehículo (DD/MM/AAAA): ')
    
    # diccionario con los datos del auto                
    auto = {
        'Id':(f"A-{id_auto:04d}"),
        PATENTE: patente,
        MARCA: marca, 
        MODELO: modelo,
        YEAR: year,
        KILOMETROS: kilometros,
        PRECIO: precio,
        ESTADO:estado,
        FECHA: fecha_ingreso
    }
    stock_autos.append(auto) # guarda el diccionario en una lista
    guardar_stock(stock_autos) # guarda la lista en json

def id_vehiculo(stock_autos): #función para asignar el número de identificación al auto
    if len(stock_autos) == 0: #si la lista está vacía asigna el valor 1
        id_auto = 1
    else:
        id_auto = int(max(auto['Id'].split('-') [1] for auto in stock_autos)) + 1 #si ya tiene autos cargados busca el id máximo y le suma uno
    return id_auto

def ingreso_patente(stock_autos, msj:str):
    while True:
        patente = input(msj).upper()
                
        if busqueda_patente(stock_autos, patente): #verificamos que la pantente no esté registrada
            mensaje('Patente existente. Debe ingresar una diferente', style='error')
        else:
            return patente

def estado_vehiculo(): #función para elegir el estado del auto
    while True:
        menu_estado_vehiculo() # llama a la parte que muestra en pantalla
        
        opcion = ingresar_entero('Elija una opcion: ')
    
        match opcion:
            case 1:
                estado = 'DISPONIBLE'
                break
            case 2:
                estado = 'RESERVADO'
                break
            case 3:
                estado = 'VENDIDO'
                break
            case 4:
                estado = 'EN TALLER'
                break
            case _:
                mensaje('Opción no válida. Intente nuevamente', style='error')
    return estado


def menu_baja_auto(stock_autos): #función para dar de baja un auto
    if len(stock_autos) == 0: #primero verificamos que el stock contenga datos cargados
        mensaje ('El stock se encuentra VACÍO', style='info')
        return

    while True:
        menu_baja() # llama a la parte que muestra en pantalla
        
        opcion = ingresar_entero('Elija una opcion: ')
    
        match opcion:
            case 1:
                baja_patente(stock_autos)
            case 2:
                baja_modelo_year(stock_autos)
            case 0:
                break
            case _:
                mensaje('Opción no válida. Intente nuevamente', style='error')
                
                
def baja_patente(stock_autos): #función para dar de baja el auto por medio de la patente
    patente = input('Ingrese la patente del vehículo a dar de baja: ').upper()
    
    auto = busqueda_patente(stock_autos, patente)
    
    if auto: #pedimos confirmación de la baja
        conf = confirmacion('Está seguro que quiere eliminar el vehículo? (S/N)', style='info')
        
        if conf == 'N':
            mensaje('Operación cancelada', style='info')
            return
        
        else:
            stock_autos.remove(auto) #si se acepta, se elimina y se guarda el stock
            guardar_stock(stock_autos)
            mensaje('Vehículo eliminado', style='ok')
    
    else:
        mensaje('No se encontró vehículo', style='info')
         
def baja_modelo_year(stock_autos): #función para dar de baja el auto por medio del modelo y el año
    modelo = input('Ingrese el modelo del vehículo: ').upper ()
    year = ingresar_year('Ingrese el año del vehículo: ')
    
    for auto in stock_autos: 
        if modelo == auto[MODELO] and year == auto[YEAR]: #pedimos confirmación de la baja
            conf = confirmacion('Está seguro que quiere eliminar el vehículo? (S/N)', style='info')
            
            if conf == 'N':
                mensaje('Operación cancelada', style='info')
                return
            
            else:
                stock_autos.remove(auto) #si se acepta, se elimina y se guarda el stock
                guardar_stock(stock_autos)
                mensaje('Vehículo eliminado', style='ok')
                return
            
    mensaje('No se encontró vehículo con esa descripción', style='error')

def modifica_auto(stock_autos): #función para modificar datos del auto
    while True:
        menu_modifica_auto() # llama a la parte que muestra en pantalla
        
        opcion = ingresar_entero('Elija una opcion: ')
        
        match opcion:
            case 1:
                patente = input('Ingrese la patente de vehículo a modificar: ').upper()
                auto = busqueda_patente(stock_autos, patente)
                
                if auto:
                    mensaje('vehículo encontrado', style='info')
                    if modifica_variable(stock_autos, auto):
                        guardar_stock(stock_autos)
                else:
                    mensaje('No se encontró el vehículo', style='info')
            case 0:
                break
            case _:
                mensaje('Opción no válida. Intente nuevamente', style='error')
            
def modifica_variable(stock_autos, auto): #Función para elegir la variable a modificar
    cambio = False
    
    while True:
        if auto:
            menu_modifica_variable() # llama a la parte que muestra en pantalla
            
            opcion = ingresar_entero('Elija una opcion: ')
            match opcion:
                
                case 1:
                    cambio_patente(stock_autos, auto)
                    cambio = True
                case 2:
                    auto[MARCA] = input('Ingrese la marca del vehículo: ').upper()
                    cambio = True
                case 3:
                    auto[MODELO] = input('Ingrese el modelo del vehículo: ').upper()
                    cambio = True
                case 4:
                    auto[YEAR] = ingresar_year('Ingrese el año del vehículo: ')
                    cambio = True
                case 5:
                    auto[KILOMETROS] = ingresar_entero('Ingrese el kilometraje del vehículo: ')
                    cambio = True
                case 6:
                    auto[PRECIO] = ingresar_float('Ingrese el precio del vehículo: ')
                    cambio = True
                case 7:
                    auto[ESTADO] = estado_vehiculo()
                    cambio = True
                case 8:
                    auto[FECHA] = fecha('Ingrese la fecha de ingreso del vehículo (DD/MM/AAAA): ')
                    cambio = True
                case 0:
                    return
                case _:
                    mensaje('Opción no válida. Intente nuevamente', style='error')
                    
            if cambio: #guardamos los cambios en el stock
                mensaje('Modificación realizada', style='ok')
                guardar_stock(stock_autos)
    return cambio
                
def cambio_patente(stock_autos, auto): #función para cambiar el número de patente
    while True:
        nueva_patente = input('Ingrese la patente del vehículo: ').upper()
    
        if busqueda_patente(stock_autos, nueva_patente): #verificamos que la patente no exista
            mensaje('La patente ya existe', style='info')
            
        else:
            auto[PATENTE] = nueva_patente
            return
    return




