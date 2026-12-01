
from rich.table import Table
from .constantes import DNI, NOMBRE, APELLIDO, TELEFONO, EMAIL, LOCALIDAD, BUSQUEDA, COMPRA_RESERVA
from utilidades import (ingresar_entero, mensaje, console, ingreso_letras, 
                        menu_entrada_consulta_cli, menu_buscar_cli)


def busqueda_dni(clientes, dni):
    for cliente in clientes:
        if dni == cliente [DNI]:
            return cliente
    return

def menu_consulta_cli(clientes):
    while True:
        menu_entrada_consulta_cli()
        
        opcion = ingresar_entero('Elija una opcion: ')    

        match opcion:
            case 1:
                listado_clientes(clientes)
            case 2:
                buscar_clientes(clientes)
            case 0:
                break
            case _:
                mensaje('Opción no válida. Intente nuevamente', style='error')

def listado_clientes(clientes):
    encontrados = []
    
    if len(clientes)==0:
        mensaje ('No hay clientes registrados', style='error')
        return
    else:
        for cliente in clientes:
            encontrados.append(cliente)
        
        if encontrados:
            respuesta_pantalla_cli (encontrados, clientes)

def buscar_clientes(clientes):
    if len(clientes)==0:
        mensaje ('No hay clientes registrados', style='error')
        return
    
    while True:
        menu_buscar_cli()
        
        opcion = ingresar_entero('Elija una opcion: ')
        
        match opcion:
            case 1:
                buscar_x_dni(clientes)
            case 2:
                buscar_nombre(clientes)
            case 3:
                buscar_apellido(clientes)
            #case 4:
                #pass
            case 0:
                break
            case _:
                mensaje('Opción no válida. Intente nuevamente', style='error')
        
def buscar_x_dni(clientes):
    dni = ingresar_entero('Ingrese el número de DNI (sin puntos) del cliente: ')        
    encontrados = []   
    for cliente in clientes:
        if dni == cliente[DNI]:
            encontrados.append(cliente)
            
    if encontrados:    
        detalle_pantalla_cli(encontrados, clientes)
        return
    
    else:
        mensaje(f'No hay clientes registrado con el DNI {dni}', style='error')
        return

def buscar_nombre(clientes):
    nombre = ingreso_letras('Ingrese el nombre (o parte) del cliente: ').upper()
    encontrados = []
    
    for cliente in clientes:
        if nombre in cliente[NOMBRE]:
            encontrados.append(cliente)
            
    if encontrados:
        respuesta_pantalla_cli (encontrados, clientes)
    else:
        mensaje(f'No hay clientes registrado con el nombre {nombre}', style='error')
        return

def buscar_apellido(clientes):
    apellido = ingreso_letras('Ingrese el apellido (o parte) del cliente : ').upper()
    encontrados = []
    
    for cliente in clientes:
        if apellido in cliente[APELLIDO]:
            encontrados.append(cliente)
            
    if encontrados:
        respuesta_pantalla_cli (encontrados, clientes)
    else:
        mensaje(f'No hay clientes registrado con el apellido {apellido}', style='error')
        return

def respuesta_pantalla_cli(encontrados, clientes):
    
    console.print("="*102, style='titulo')
    
    table = Table(title="LISTADO CLIENTES", title_style='titulo')
    
    table.add_column("N. INT", header_style='titulo')
    table.add_column("DNI", header_style='menu')
    table.add_column("NOMBRE", header_style='text')
    table.add_column("APELLIDO", header_style='info')
    
    for cliente in encontrados:   
        table.add_row(f'[titulo]{str(cliente['Id'])}[/]', 
                       f'[menu]{(cliente[DNI])}[/]', 
                       f'[text]{(cliente[NOMBRE])}[/]', 
                       f'[info]{(cliente[APELLIDO])}[/]') 
    
    console.print(table)
    opcion_seguir(clientes)
    return

def detalle_pantalla_cli(encontrados, clientes): 
    
    cliente = encontrados[0]
    console.print("="*50, style='titulo')
    
    table = Table(title=f"DETALLE CLIENTE - ID {cliente['Id']}", title_style='titulo')
    
    table.add_column("", header_style='titulo')
    table.add_column("", header_style='menu')
    for cliente in encontrados:             
        
        table.add_row("DNI", f'[menu]{(cliente[DNI])}[/]') 
        table.add_row("NOMBRE", f'[text]{(cliente[NOMBRE])}[/]') 
        table.add_row("APELLIDO", f'[info]{(cliente[APELLIDO])}[/]') 
        table.add_row("TELEFONO", f'[est]{str(cliente[TELEFONO])}[/]') 
        table.add_row("EMAIL", f'[menu]{str(cliente[EMAIL])}[/]') 
        table.add_row("LOCALIDAD", f'[precio]{cliente[LOCALIDAD]}[/]') 
        table.add_row("BUSQUEDA", f'[est]{(cliente[BUSQUEDA])}[/]')
        compras = '\n'.join(f"{c['Id venta']} - {c['Id auto']}" for c in cliente[COMPRA_RESERVA]) or 'Sin compras registradas'
        table.add_row("COMRA - RESERVA", f'[est]{compras}[/]') 
    
    console.print(table)
    
    opcion_modifica(clientes, cliente)
    return

def opcion_seguir(clientes):
    opcion = ingresar_entero('Presione el N° de Id o "0" para salir: ')
    encontrados = [] 

    for cliente in clientes:
        if opcion == int(cliente['Id'].split('-')[1]):
            encontrados.append(cliente)
            detalle_pantalla_cli(encontrados, clientes)
            
        elif opcion == 0:
            return 
    
        
def opcion_modifica(clientes, cliente):
    from .manejo_clientes import modifica_variable_cliente    
    opcion = ingreso_letras('Presione "M" para modificar o "S" para salir: ').upper()

    if opcion == "M":
        modifica_variable_cliente(clientes, cliente)
        
    elif opcion == "S":
        return    
