
from rich.table import Table
from .constantes import ID_AUTO, ID_CLI, ID_VEND, FECHA, PRECIO, FORMA, ESTADO, ESTADO_VENT
from utilidades import ingresar_entero, console, mensaje, menu_entrada_consulta_vent, menu_buscar_vent


def busqueda_id(ventas, id_vent):
    for venta in ventas:
        if id_vent == venta['Id']:
            return venta
    return

def menu_consulta_ventas(ventas):
    while True:
        menu_entrada_consulta_vent()
        
        opcion = ingresar_entero('Elija una opcion: ')    

        match opcion:
            case 1:
                listado_ventas(ventas)
            case 2:
                buscar_venta(ventas)
            case 0:
                break
            case _:
                mensaje('Opción no válida. Intente nuevamente', style='error')
                
def listado_ventas(ventas):
    encontrados = []
    
    if len(ventas)==0:
        mensaje ('No hay ventas registradas', style='error')
        return
    else:
        for venta in ventas:
            encontrados.append(venta)
        
        if encontrados:
            respuesta_pantalla_vent (encontrados, ventas)

def buscar_venta(ventas):
    while True:
        menu_buscar_vent()
        
        opcion = ingresar_entero('Elija una opcion: ')    
        
        match opcion:
            case 1:
                buscar_x_patente(ventas)
            case 2:
                buscar_x_dni_cli(ventas)
            case 3:
                buscar_x_dni_vend(ventas)
            case 0:
                break
            case _:
                mensaje('Opción no válida. Intente nuevamente', style='error')

def buscar_x_patente(ventas):
    from stock_autos import buscar_id_auto
    
    id_auto = buscar_id_auto('Ingrese la patente de vehículo: ') 
    encontrados = []
    
    for venta in ventas:
        if id_auto == venta[ID_AUTO]:
            encontrados.append(venta)
    if encontrados:
        respuesta_pantalla_vent(encontrados, ventas)
    else:
        mensaje(f'No hay ventas con el "ID" {id_auto}', style='error')

def buscar_x_dni_cli(ventas):
    from clientes import busqueda_id_cli
    
    id_cli = busqueda_id_cli('Ingrese el DNI del cliente (sin puntos): ')     
    encontrados = []
    
    for venta in ventas:
        if id_cli == venta[ID_CLI]:
            encontrados.append(venta)
    if encontrados:
        respuesta_pantalla_vent(encontrados, ventas)
    else:
        mensaje(f'No hay ventas con el "ID" {id_cli}', style='error')

def buscar_x_dni_vend(ventas):
    from vendedores import busqueda_id_vend
    
    id_vend = busqueda_id_vend('Ingrese el DNI del cliente (sin puntos): ')     
    encontrados = []
    
    for venta in ventas:
        if id_vend == venta[ID_VEND]:
            encontrados.append(venta)
    if encontrados:
        respuesta_pantalla_vent(encontrados, ventas)
    else:
        mensaje(f'No hay ventas del vendedor con el "ID" {id_vend}', style='error')

def respuesta_pantalla_vent(encontrados, ventas):
    
    console.print("="*132, style='titulo')
    
    table = Table(title="LISTADO VENTAS", title_style='titulo')
    
    table.add_column("N. INT", header_style='titulo')
    table.add_column("ESTADO DE LA VENTA", header_style='est')
    table.add_column("ID VEHÍCULO", header_style='text')
    table.add_column("ID CLIENTE", header_style='text')
    table.add_column("ID VENDEDOR", header_style='text')
    table.add_column("FECHA DE VENTA", header_style='menu')
    table.add_column("PRECIO FINAL",header_style='precio')
    table.add_column("FORMA DE PAGO", header_style='menu')
    table.add_column("ESTADO", header_style='est')
    
    
    for venta in encontrados:   
        table.add_row(f'[titulo]{str(venta['Id'])}[/]',
                      f'[est]{(venta[ESTADO_VENT])}[/]',  
                      f'[menu]{(venta[ID_AUTO])}[/]', 
                      f'[text]{(venta[ID_CLI])}[/]', 
                      f'[text]{(venta[ID_VEND])}[/]',
                      f'[menu]{(venta[FECHA])}[/]',
                      f'[precio]{venta[PRECIO]:.2f}[/]',
                      f'[menu]{(venta[FORMA])}[/]',
                      f'[est]{(venta[ESTADO])}[/]' 
                      )
    
    console.print(table)
    opcion_seguir(ventas)
    return

def opcion_seguir(ventas):
    from .manejo_ventas import modifica_estado_vent
    opcion = ingresar_entero('Presione el N° de Id para modificar o "0" para salir: ')
    
    if opcion == 0:
        return 
    for venta in ventas:
        if opcion == int(venta['Id'].split('-')[1]):
            modifica_estado_vent(ventas, venta)
            

