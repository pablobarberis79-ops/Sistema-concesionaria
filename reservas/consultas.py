
from rich.table import Table
from .constantes import ID_AUTO, ID_CLI, ID_VEND, FECHA, DEPOSIT, FECHA_LIM, ESTADO_RES
from utilidades import ingresar_entero, console, mensaje, menu_entrada_consulta_res, menu_buscar_res

def busqueda_id(reservas, id_res):
    for reserva in reservas:
        if id_res == reserva['Id']:
            return reserva
    return

def menu_consulta_reservas(reservas):
    while True:
        menu_entrada_consulta_res()
        
        opcion = ingresar_entero('Elija una opcion: ')    

        match opcion:
            case 1:
                listado_reservas(reservas)
            case 2:
                buscar_reserva(reservas)
            case 0:
                break
            case _:
                mensaje('Opción no válida. Intente nuevamente', style='error')
                
def listado_reservas(reservas):
    encontrados = []
    
    if len(reservas)==0:
        mensaje ('No hay reservas registradas', style='error')
        return
    else:
        for reserva in reservas:
            encontrados.append(reserva)
        
        if encontrados:
            respuesta_pantalla_res (encontrados, reservas)

def buscar_reserva(reservas):
    while True:
        menu_buscar_res()
        
        opcion = ingresar_entero('Elija una opcion: ')    
        
        match opcion:
            case 1:
                buscar_x_patente(reservas)
            case 2:
                buscar_x_dni_cli(reservas)
            case 3:
                buscar_x_dni_vend(reservas)
            case 0:
                break
            case _:
                mensaje('Opción no válida. Intente nuevamente', style='error')

def buscar_x_patente(reservas):
    from stock_autos import buscar_id_auto
    
    id_auto = buscar_id_auto('Ingrese la patente de vehículo: ') 
    encontrados = []
    
    for reserva in reservas:
        if id_auto == reserva[ID_AUTO]:
            encontrados.append(reserva)
    if encontrados:
        respuesta_pantalla_res(encontrados, reservas)
    else:
        mensaje(f'No hay reservas con el "ID" {id_auto}', style='error')

def buscar_x_dni_cli(reservas):
    from clientes import busqueda_id_cli
    
    id_cli = busqueda_id_cli('Ingrese el DNI del cliente (sin puntos): ')     
    encontrados = []
    
    for reserva in reservas:
        if id_cli == reserva[ID_CLI]:
            encontrados.append(reserva)
    if encontrados:
        respuesta_pantalla_res(encontrados, reservas)
    else:
        mensaje(f'No hay reservas con el "ID" {id_cli}', style='error')

def buscar_x_dni_vend(reservas):
    from vendedores import busqueda_id_vend
    
    id_vend = busqueda_id_vend('Ingrese el DNI del cliente (sin puntos): ')     
    encontrados = []
    
    for reserva in reservas:
        if id_vend == reserva[ID_VEND]:
            encontrados.append(reserva)
    if encontrados:
        respuesta_pantalla_res(encontrados, reservas)
    else:
        mensaje(f'No hay reservas del vendedor con el "ID" {id_vend}', style='error')

def respuesta_pantalla_res(encontrados, reservas):
    
    console.print("="*132, style='titulo')
    
    table = Table(title="LISTADO RESERVAS", title_style='titulo')
    
    table.add_column("N. INT", header_style='titulo')
    table.add_column("ID VEHÍCULO", header_style='text')
    table.add_column("ID CLIENTE", header_style='text')
    table.add_column("ID VENDEDOR", header_style='text')
    table.add_column("FECHA DE RESERVA", header_style='menu')
    table.add_column("MONTO SEÑA",header_style='precio')
    table.add_column("FECHA LÍMITE", header_style='menu')
    table.add_column("ESTADO DE LA RESERVA", header_style='est')
        
    for reserva in encontrados:   
        table.add_row(f'[titulo]{str(reserva['Id'])}[/]',
                      f'[menu]{(reserva[ID_AUTO])}[/]', 
                      f'[text]{(reserva[ID_CLI])}[/]', 
                      f'[text]{(reserva[ID_VEND])}[/]',
                      f'[menu]{(reserva[FECHA])}[/]',
                      f'[precio]{reserva[DEPOSIT]:.2f}[/]',
                      f'[menu]{(reserva[FECHA_LIM])}[/]',
                      f'[est]{(reserva[ESTADO_RES])}[/]' 
                      )
    
    console.print(table)
    opcion_seguir(reservas)
    return

def opcion_seguir(reservas):
    from .manejo_reservas import modifica_var_res
    opcion = ingresar_entero('Presione el N° de Id para modificar o "0" para salir: ')
    
    if opcion == 0:
        return 
    for reserva in reservas:
        if opcion == int(reserva['Id'].split('-')[1]):
            modifica_var_res(reservas, reserva)
