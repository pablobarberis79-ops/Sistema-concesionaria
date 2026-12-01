"""
Este módulo fue desarrollado por
BARBERIS Pablo Cesar
creado el 04/06/2026
última modificación 23/07/2026

"""
from rich.table import Table
from rich.console import Console

#importación de constantes y funciones
from .constantes import PATENTE, MARCA, MODELO, YEAR, KILOMETROS, PRECIO, ESTADO, FECHA
from utilidades import (ingresar_entero, ingresar_float, ingresar_year,
                        mensaje, menu_entrada_consulta, menu_buscar_auto, menu_consulta_auto, console)


def menu_consulta(stock_autos):
    while True:
        menu_entrada_consulta() # llama a la parte que muestra en pantalla
        
        opcion = ingresar_entero('Elija una opcion: ')
    
        match opcion:
            case 1:
                listado_stock(stock_autos)
            case 2:    
                buscar_auto(stock_autos)
            case 3:
                consulta_stock(stock_autos)
            case 0:
                break
            case _:
                mensaje('Opción no válida. Intente nuevamente', style='error')

def listado_stock(stock_autos): #esta función es para listar los autos en stock
    encontrados = []
    if len(stock_autos) == 0: # verificación si hay algo cargado en stock
        mensaje ('El stock se encuentra VACÍO', style='info')
        return
        
    else:
        for auto in stock_autos:
            encontrados.append(auto)
            
        if encontrados:    
            respuesta_pantalla(encontrados, stock_autos)  
  
def buscar_auto(stock_autos): #esta función es para consultar los autos en stock
    if len(stock_autos) == 0: # verificación si hay algo cargado en stock
        mensaje('El stock se encuentra VACÍO', style='info')
        return

    while True:
        menu_buscar_auto() # llama a la parte que muestra en pantalla
        
        opcion = ingresar_entero('Elija una opcion: ')
    
        match opcion:
            case 1:
                consulta_id(stock_autos)
            case 2:    
                consulta_patente(stock_autos)
            case 0:
                break
            case _:
                mensaje('Opción no válida. Intente nuevamente', style='error')


def consulta_stock(stock_autos): #esta función es para consultar los autos en stock
    if len(stock_autos) == 0: # verificación si hay algo cargado en stock
        mensaje('El stock se encuentra VACÍO', style='info')
        return

    while True:
        menu_consulta_auto() # llama a la parte que muestra en pantalla
        
        opcion = ingresar_entero('Elija una opcion: ')
    
        match opcion:
            case 1:
                consulta_marca(stock_autos)
            case 2:
                consulta_modelo(stock_autos)
            case 3:
                consulta_year(stock_autos)
            case 4:
                consulta_precio(stock_autos)
            case 5:
                consulta_estado(stock_autos)
            case 0:
                break
            case _:
                mensaje('Opción no válida. Intente nuevamente', style='error')

def consulta_id(stock_autos): #función para consultar los autos en stock por el número interno
    id_auto = ingresar_entero('Ingrese el número interno del vehículo: ')
    encontrados = []
    
    for auto in stock_autos:
        if id_auto == int(auto['Id'].split('-')[1]):
            encontrados.append(auto) #guardamos el auto encontrado en una lista
        
        if encontrados:    
            respuesta_pantalla(encontrados, stock_autos) #muestra en pantalla el auto
            return
        
    mensaje('No se encontró un vehículo con ese número interno', style='info')
    return


def consulta_patente(stock_autos): #función para consultar los autos en stock por la patente
    patente = input('Ingrese la patente del vehículo a consultar: ').upper()
    encontrados = []
    
    for auto in stock_autos:
        if patente == auto[PATENTE]:
            encontrados.append(auto) #igual a caso anterior
        
    if encontrados:    
        respuesta_pantalla(encontrados, stock_autos)
        return
    
    mensaje('No se encontró un vehículo con esa patente', style='info')
    return

def consulta_marca(stock_autos): #función para consultar los autos en stock por la marca
    marca = input('Ingrese la marca del vehículo a consultar: ').upper()
    encontrados = []
    
    for auto in stock_autos:
        if marca == auto[MARCA]:
            encontrados.append(auto)
        
    if encontrados: 
        respuesta_pantalla(encontrados, stock_autos)
                   
    else :
        mensaje('No se encontraron vehículos de esa marca', style='info')
    return

def consulta_modelo(stock_autos): #función para consultar los autos en stock por el modelo
    modelo = input('Ingrese el modelo del vehículo a consultar: ').upper()
    encontrados = []
    
    for auto in stock_autos:
        if modelo == auto[MODELO]:
            encontrados.append(auto)
        
    if encontrados:
        respuesta_pantalla(encontrados, stock_autos) 
                
    else :
        mensaje('No se encontraron vehículos de ese modelo', style='info')
    return

def consulta_year(stock_autos): #función para consultar los autos en stock por el año
    year = ingresar_year('Ingrese el año del vehículo: ')
    encontrados = []
    
    for auto in stock_autos:
        if year == auto[YEAR]:
            encontrados.append(auto)
        
    if encontrados: 
        respuesta_pantalla(encontrados, stock_autos)
                    
    else :
        mensaje('No se encontraron vehículos de ese año', style='info')
    return

def consulta_precio(stock_autos): #función para consultar los autos en stock por rago de precio
    precio_min = ingresar_float('Ingrese el precio mínimo: ')
    precio_max = ingresar_float('Ingrese el precio máximo: ')
    encontrados = []
    
    for auto in stock_autos:
        if precio_min <= auto[PRECIO] <= precio_max:
           encontrados.append(auto)
        
    if encontrados: 
        respuesta_pantalla(encontrados, stock_autos)
               
    else :
        mensaje('No se encontraron vehículos de ese precio', style='info') 
    return

def consulta_estado(stock_autos): #función para consultar los autos en stock por estado del auto
    estado = input('Ingrese el estado del vehículo: ').upper()
    encontrados = []
    
    for auto in stock_autos:
        if estado == auto[ESTADO]:
            encontrados.append(auto)
        
    if encontrados: 
        respuesta_pantalla(encontrados, stock_autos)
            
    else :
        mensaje('No se encontraron vehículos de ese año', style='info')
    return encontrados

def respuesta_pantalla(encontrados, stock_autos): #función para mostar en pantalla el resultado de una busqueda
    
    console.print("="*102, style='titulo')
    
    table = Table(title="VEHÍCULOS EN STOCK", title_style='titulo')
    
    table.add_column("N. INT", header_style='titulo')
    table.add_column("PATENTE", header_style='menu')
    table.add_column("MARCA", header_style='text')
    table.add_column("MODELO", header_style='info')
    table.add_column("AÑO", header_style='est')
    table.add_column("KILOMETROS", header_style='menu')
    table.add_column("PRECIO",header_style='precio')
    table.add_column("ESTADO", header_style='est')
    table.add_column("FECHA INGRESO", header_style='menu')
    
    for auto in encontrados:   
        table.add_row(f'[titulo]{(auto['Id'])}[/]', 
                      f'[menu]{(auto[PATENTE])}[/]', 
                      f'[text]{(auto[MARCA])}[/]', 
                      f'[info]{(auto[MODELO])}[/]', 
                      f'[est]{str(auto[YEAR])}[/]', 
                      f'[menu]{str(auto[KILOMETROS])}[/]', 
                      f'[precio]{auto[PRECIO]:.2f}[/]', 
                      f'[est]{(auto[ESTADO])}[/]', 
                      f'[menu]{(auto[FECHA])}[/]')
    
    console.print(table)
    opcion_seguir(stock_autos)
    return

def busqueda_patente(stock_autos, patente): #función para buscar un auto por patente
    for auto in stock_autos:
        if patente == auto [PATENTE]:
            return auto
    return None

def opcion_seguir(stock_autos):
    from .manejo_stock import modifica_variable
    opcion = ingresar_entero('Presione el N° de "Id" para modificar o "0" para salir: ')

    if opcion == 0:
        return 
    for auto in stock_autos:
        if opcion == int(auto['Id'].split('-')[1]):
            modifica_variable(stock_autos, auto)

