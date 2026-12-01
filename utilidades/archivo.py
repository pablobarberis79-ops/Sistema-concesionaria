"""
Este módulo fue desarrollado por
BARBERIS Pablo Cesar
creado el 04/06/2026
última modificación 12/07/2026

"""

from .constantes import (RUTA_STOCK, CARPETA_DATOS, RUTA_CLIENTES, 
                         RUTA_VENDEDORES, RUTA_VENTAS, RUTA_RESERVAS) # se importan constantes
import json

CARPETA_DATOS.mkdir(parents=True, exist_ok=True) #crea la carpeta si no existe



def cargar_stock (): #función para cargar el archivo base de dato
    try:
        with open(RUTA_STOCK, 'r', encoding='utf-8') as archivo:
            return json.load (archivo)
    
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def guardar_stock (stock_autos):  #función para guardar el archivo base de dato
    with open(RUTA_STOCK, 'w', encoding='utf-8') as archivo:
        json.dump (stock_autos, archivo, indent=4, ensure_ascii=False)
        archivo.write ('\n')

def cargar_clientes (): #función para cargar el archivo base de dato
    try:
        with open(RUTA_CLIENTES, 'r', encoding='utf-8') as archivo:
            return json.load (archivo)
    
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def guardar_clientes (clientes):  #función para guardar el archivo base de dato
    with open(RUTA_CLIENTES, 'w', encoding='utf-8') as archivo:
        json.dump (clientes, archivo, indent=4, ensure_ascii=False)
        archivo.write ('\n')

def cargar_vendedores (): #función para cargar el archivo base de dato
    try:
        with open(RUTA_VENDEDORES, 'r', encoding='utf-8') as archivo:
            return json.load (archivo)
    
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def guardar_vendedores (vendedores):  #función para guardar el archivo base de dato
    with open(RUTA_VENDEDORES, 'w', encoding='utf-8') as archivo:
        json.dump (vendedores, archivo, indent=4, ensure_ascii=False)
        archivo.write ('\n')

def cargar_ventas (): #función para cargar el archivo base de dato
    try:
        with open(RUTA_VENTAS, 'r', encoding='utf-8') as archivo:
            return json.load (archivo)
    
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def guardar_ventas (ventas):  #función para guardar el archivo base de dato
    with open(RUTA_VENTAS, 'w', encoding='utf-8') as archivo:
        json.dump (ventas, archivo, indent=4, ensure_ascii=False)
        archivo.write ('\n')

def cargar_reservas (): #función para cargar el archivo base de dato
    try:
        with open(RUTA_RESERVAS, 'r', encoding='utf-8') as archivo:
            return json.load (archivo)
    
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def guardar_reservas (reservas):  #función para guardar el archivo base de dato
    with open(RUTA_RESERVAS, 'w', encoding='utf-8') as archivo:
        json.dump (reservas, archivo, indent=4, ensure_ascii=False)
        archivo.write ('\n')