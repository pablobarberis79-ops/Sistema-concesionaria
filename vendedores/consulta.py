from rich.table import Table
from .constantes import DNI, NOMBRE, APELLIDO, TELEFONO, EMAIL, PORCENTAJE, FECHA_INGRESO, ESTADO, VENTAS, COMISIONES
from utilidades import (ingresar_entero, mensaje, console, ingreso_letras, menu_entrada_consulta_vend, menu_buscar_vend)


def busqueda_dni(vendedores, dni):
    for vendedor in vendedores:
        if dni == vendedor [DNI]:
            return vendedor
    return

def menu_consulta_vendedores(vendedores):
    while True:
        menu_entrada_consulta_vend()
        
        opcion = ingresar_entero('Elija una opcion: ')    

        match opcion:
            case 1:
                listado_vendedores(vendedores)
            case 2:
                buscar_vendedores(vendedores)
            case 0:
                break
            case _:
                mensaje('Opción no válida. Intente nuevamente', style='error')

def listado_vendedores(vendedores):
    encontrados = []
    
    if len(vendedores)==0:
        mensaje ('No hay vendedores registrados', style='error')
        return
    else:
        for vendedor in vendedores:
            encontrados.append(vendedor)
        
        if encontrados:
            respuesta_pantalla_vend (encontrados, vendedores)

def buscar_vendedores(vendedores):
    if len(vendedores)==0:
        mensaje ('No hay vendedores registrados', style='error')
        return
    
    while True:
        menu_buscar_vend()
        
        opcion = ingresar_entero('Elija una opcion: ')
        
        match opcion:
            case 1:
                buscar_x_dni(vendedores)
            case 2:
                buscar_nombre(vendedores)
            case 3:
                buscar_apellido(vendedores)
            #case 4:
                #pass
            case 0:
                break
            case _:
                mensaje('Opción no válida. Intente nuevamente', style='error')
        
def buscar_x_dni(vendedores):
    dni = ingresar_entero('Ingrese el número de DNI (sin puntos) del vendedor: ')        
    encontrados = []   
    for vendedor in vendedores:
        if dni == vendedor[DNI]:
            encontrados.append(vendedor)
            
    if encontrados:    
        detalle_pantalla_vend(encontrados, vendedores)
        return
    
    else:
        mensaje(f'No hay vendedores registrado con el DNI {dni}', style='error')
        return

def buscar_nombre(vendedores):
    nombre = ingreso_letras('Ingrese el nombre (o parte) del vendedor: ').upper()
    encontrados = []
    
    for vendedor in vendedores:
        if nombre in vendedor[NOMBRE]:
            encontrados.append(vendedor)
            
    if encontrados:
        respuesta_pantalla_vend (encontrados, vendedores)
    else:
        mensaje(f'No hay vendedores registrado con el nombre {nombre}', style='error')
        return

def buscar_apellido(vendedores):
    apellido = ingreso_letras('Ingrese el apellido (o parte) del vendedor : ').upper()
    encontrados = []
    
    for vendedor in vendedores:
        if apellido in vendedor[APELLIDO]:
            encontrados.append(vendedor)
            
    if encontrados:
        respuesta_pantalla_vend(encontrados, vendedores)
    else:
        mensaje(f'No hay vendedores registrado con el apellido {apellido}', style='error')
        return

def respuesta_pantalla_vend(encontrados, vendedores):
    
    console.print("="*102, style='titulo')
    
    table = Table(title="LISTADO VENDEDORES", title_style='titulo')
    
    table.add_column("N. INT", header_style='titulo')
    table.add_column("DNI", header_style='menu')
    table.add_column("NOMBRE", header_style='text')
    table.add_column("APELLIDO", header_style='info')
    
    for vendedor in encontrados:   
        table.add_row(f'[titulo]{str(vendedor['Id'])}[/]', 
                       f'[menu]{(vendedor[DNI])}[/]', 
                       f'[text]{(vendedor[NOMBRE])}[/]', 
                       f'[info]{(vendedor[APELLIDO])}[/]') 
    
    console.print(table)
    opcion_seguir(vendedores)
    return

def detalle_pantalla_vend(encontrados, vendedores): 
    
    vendedor = encontrados[0]
    console.print("="*50, style='titulo')
    
    table = Table(title=f"DETALLE VENDEDOR - ID {vendedor['Id']}", title_style='titulo')
    
    table.add_column("", header_style='titulo')
    table.add_column("", header_style='menu')
    
    for vendedor in encontrados:       
        
        table.add_row("DNI", f'[menu]{(vendedor[DNI])}[/]') 
        table.add_row("NOMBRE", f'[text]{(vendedor[NOMBRE])}[/]') 
        table.add_row("APELLIDO", f'[info]{(vendedor[APELLIDO])}[/]') 
        table.add_row("TELEFONO", f'[est]{str(vendedor[TELEFONO])}[/]') 
        table.add_row("EMAIL", f'[menu]{str(vendedor[EMAIL])}[/]') 
        table.add_row("PORCENTAJE", f'[precio]{vendedor[PORCENTAJE]}[/]') 
        table.add_row("FECHA DE INGRESO", f'[est]{(vendedor[FECHA_INGRESO])}[/]')
        table.add_row("ESTADO", f'[menu]{str(vendedor[ESTADO])}[/]')
        ventas = '\n'.join(f"{v.get('Id venta', v.get('Id reserva', '?'))} - Comision= {v['Comision']}" for v in vendedor[VENTAS]) or 'Sin ventas registradas'
        table.add_row("VENTAS", f'[est]{ventas}[/]')
        table.add_row("COMICIONES", f'[est]{(vendedor[COMISIONES])}[/]')    
    
    console.print(table)
    
    opcion_modifica(vendedores, vendedor)
    return

def opcion_seguir(vendedores):
    opcion = ingresar_entero('Presione el N° de Id o "0" para salir: ')
    encontrados = [] 

    if opcion == 0:
            return 
        
    for vendedor in vendedores:
        if opcion == int(vendedor['Id'].split('-')[1]):
            encontrados.append(vendedor)
            detalle_pantalla_vend(encontrados, vendedores)
               
        
def opcion_modifica(vendedores, vendedor):
    from .manejo_vendedores import modifica_variable_vendedor    
    opcion = ingreso_letras('Presione "M" para modificar o "S" para salir: ').upper()

    if opcion == "M":
        modifica_variable_vendedor(vendedores, vendedor)
        
    elif opcion == "S":
        return    