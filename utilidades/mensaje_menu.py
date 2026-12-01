"""
Este módulo fue desarrollado por
BARBERIS Pablo Cesar
creado el 04/06/2026
última modificación 05/07/2026

"""
#importación libreria rich para darle visual a los menues y mensajes 
from rich.console import Console
from rich.theme import Theme
from rich.style import Style

tema_custom = Theme({'ok':'bold dark_green', 'error': 'bold red', 'titulo':'bold blue', 
                    'text': 'blue', 'info':'dodger_blue1', 'menu': 'blue1', 'precio':'green',
                    'est':'yellow', 'titulo_1': 'green4', 'menu_cli':'magenta', 'menu_vend':'bright_blue',
                    'menu_vent':'bright_green', 'menu_res':'cyan'})


console = Console (theme=tema_custom)


def mensaje(txt, separador=True, separador_bajo=True, style=None): # función para mostrar en pantalla los mensajes
    
    if separador:
        print('='*50)
    console.print(txt, style=style)
    if separador_bajo:
        print('='*50)
        
def menu_entrada():
        
    console.print('=============== SISTEMA CONCESIONARIA ===============', style='titulo_1')
    console.print('1.- Ingreso al stock de vehículos', style='titulo_1')
    console.print('2.- Clientes', style='titulo_1')
    console.print('3.- Ventas', style='titulo_1')
    console.print('4.- Reservas', style='titulo_1')
    console.print('5.- Vendedores', style='titulo_1')
    console.print('0.- Salir', style='titulo_1')
    console.print('======================= UNER ========================', style='titulo_1')       
        
def menu_entrada_stock(): # la parte que se ve en pantalla del menú principal del manejo de stock
    console.print('=============== STOCK VEHÍCULOS ===============', style='menu')
    console.print('1.- Ingreso vehículo al stock.', style='menu')
    console.print('2.- Baja vehículo del stock', style='menu')
    console.print('3.- Modificación datos del vehículo', style='menu')
    console.print('4.- Consulta del stock', style='menu')
    console.print('0.- Salir',  style='menu')
    console.print('==================== UNER =====================', style='menu')
    
def menu_estado_vehiculo(): # la parte que se ve en pantalla del menú de estado del vehículo
    console.print('='*40, style='menu')
    console.print('Elija el estado actual del vehículo', style='menu')
    console.print('1.- Disponible', style='menu')
    console.print('2.- Reservado', style='menu')
    console.print('3.- Vendido', style='menu')
    console.print('4.- En Taller', style='menu')
    console.print('='*40, style='menu')
    #print ('0.- salir')
    
def menu_baja(): # la parte que se ve en pantalla del menú de baja del vehículo
    console.print('========== Baja Vehículo =========', style='menu')
    console.print('1.- Baja por patente', style='menu')
    console.print('2.- Baja por modelo y año', style='menu')
    console.print('0.- Salir', style='menu')
    console.print('==================================', style='menu')

def menu_modifica_auto(): # la parte que se ve en pantalla del menú de modificación del vehículo
    console.print('='*50, style='menu')
    console.print('1.- Ingrese la patente del vehículo a modificar', style='menu')
    console.print('0.- Salir', style='menu')
    console.print('='*50, style='menu')

def menu_modifica_variable(): # la parte que se ve en pantalla del menú de modificación de variable
    console.print('='*30, style='menu')
    console.print('Que elemento desea modificar?', style='menu')
    console.print('1.- Patente', style='menu')
    console.print('2.- Marca', style='menu')
    console.print('3.- Modelo', style='menu')
    console.print('4.- Año', style='menu')
    console.print('5.- Kilómetros', style='menu')
    console.print('6.- Precio de venta', style='menu')
    console.print('7.- Estado', style='menu')
    console.print('8.- Fecha de ingreso al stock', style='menu')
    console.print('0.- Salir', style='menu')
    console.print('='*30, style='menu')
    
def menu_entrada_consulta(): # la parte que se ve en pantalla del menú consulta
    console.print('========== Consulta del Stock =========', style='menu')
    console.print('1.- Listado de los vehículos', style='menu')
    console.print('2.- Buscar vehículo', style='menu')
    console.print('3.- Filtrar vehículos', style='menu')
    console.print('0.- Salir', style='menu')
    console.print('=======================================', style='menu')
    
def menu_buscar_auto(): # la parte que se ve en pantalla del menú de busqueda
    console.print('========== Buescar Vehículo =========', style='menu')
    console.print('1.- Consulta por numero interno', style='menu')
    console.print('2.- Consulta por patente', style='menu')
    console.print('0.- Salir', style='menu')
    console.print('======================================', style='menu')
    
def menu_consulta_auto():# la parte que se ve en pantalla del menú de filtrado
    console.print('========== Consulta Vehículo =========', style='menu')
    console.print('1.- Consulta por marca', style='menu')
    console.print('2.- Consulta por modelo', style='menu')
    console.print('3.- Consulta por año', style='menu')
    console.print('4.- Consulta por precio', style='menu')
    console.print('5.- Consulta por estado', style='menu')
    console.print('0.- Salir', style='menu')
    console.print('======================================', style='menu')
    
def menu_entrada_clientes():
    console.print('================== CLIENTES ===================', style='menu_cli')
    console.print('1.- Registro nuevo cliente.', style='menu_cli')
    console.print('2.- Baja cliente', style='menu_cli')
    console.print('3.- Modificación datos del cliente', style='menu_cli')
    console.print('4.- Consulta de clientes', style='menu_cli')
    console.print('0.- Salir',  style='menu_cli')
    console.print('==================== UNER =====================', style='menu_cli')

def menu_baja_cliente():
    console.print('========== Baja cliente =========', style='menu_cli')
    console.print('1.- Baja por DNI', style='menu_cli')
    console.print('2.- Baja por nombre y apellido', style='menu_cli')
    console.print('0.- Salir', style='menu_cli')
    console.print('=================================', style='menu_cli')

def menu_modifica_cliente(): # la parte que se ve en pantalla del menú de modificación del vehículo
    console.print('='*50, style='menu_cli')
    console.print('1.- Ingrese el DNI del cliente a modificar', style='menu_cli')
    console.print('0.- Salir', style='menu_cli')
    console.print('='*50, style='menu_cli')

def menu_modifica_var_cliente():
    console.print('='*30, style='menu_cli')
    console.print('Que elemento desea modificar?', style='menu_cli')
    console.print('1.- DNI', style='menu_cli')
    console.print('2.- Nombre', style='menu_cli')
    console.print('3.- Apellido', style='menu_cli')
    console.print('4.- Teléfono', style='menu_cli')
    console.print('5.- E-mail', style='menu_cli')
    console.print('6.- Localidad', style='menu_cli')
    console.print('7.- Busqueda', style='menu_cli')
    console.print('0.- Salir', style='menu_cli')
    console.print('='*30, style='menu_cli')

def menu_entrada_consulta_cli():
    console.print('='*30, style='menu_cli')
    console.print('1.- Listado clientes', style='menu_cli')
    console.print('2.- Buscar cliente', style='menu_cli')
    console.print('0.- Salir', style='menu_cli')
    console.print('='*30, style='menu_cli')
    
def menu_buscar_cli():
    console.print('='*30, style='menu_cli')
    console.print('1.- Buscar por DNI', style='menu_cli')
    console.print('2.- Buscar por nombre', style='menu_cli')
    console.print('3.- Buscar por apellido', style='menu_cli')    
    console.print('0.- Salir', style='menu_cli')
    console.print('='*30, style='menu_cli')

def menu_entrada_vendedores():
    console.print('================= VENDEDORES ==================', style='menu_vend')
    console.print('1.- Registro nuevo vendedor.', style='menu_vend')
    console.print('2.- Baja vendedor', style='menu_vend')
    console.print('3.- Modificación datos del vendedor', style='menu_vend')
    console.print('4.- Consulta vendedores', style='menu_vend')
    console.print('0.- Salir',  style='menu_vend')
    console.print('==================== UNER =====================', style='menu_vend')

def menu_estado_vendedor(): 
    console.print('='*40, style='menu_vend')
    console.print('Elija el estado actual del vendedor', style='menu_vend')
    console.print('1.- Activo', style='menu_vend')
    console.print('2.- Inactivo', style='menu_vend')
    console.print('='*40, style='menu_vend')

def menu_baja_vendedor():
    console.print('========= Baja vendedor =========', style='menu_vend')
    console.print('1.- Baja por DNI', style='menu_vend')
    console.print('2.- Baja por nombre y apellido', style='menu_vend')
    console.print('0.- Salir', style='menu_vend')
    console.print('=================================', style='menu_vend')

def menu_modifica_vendedor(): 
    console.print('='*50, style='menu_vend')
    console.print('1.- Ingrese el DNI del vendedor a modificar', style='menu_vend')
    console.print('0.- Salir', style='menu_vend')
    console.print('='*50, style='menu_vend')

def menu_modifica_var_vendedor():
    console.print('='*30, style='menu_vend')
    console.print('Que elemento desea modificar?', style='menu_vend')
    console.print('1.- DNI', style='menu_vend')
    console.print('2.- Nombre', style='menu_vend')
    console.print('3.- Apellido', style='menu_vend')
    console.print('4.- Teléfono', style='menu_vend')
    console.print('5.- E-mail', style='menu_vend')
    console.print('6.- Porcentaje', style='menu_vend')
    console.print('7.- Fecha de ingreso', style='menu_vend')
    console.print('8.- Estado', style='menu_vend')
    console.print('0.- Salir', style='menu_vend')
    console.print('='*30, style='menu_vend')

def menu_entrada_consulta_vend():
    console.print('='*30, style='menu_vend')
    console.print('1.- Listado vendedores', style='menu_vend')
    console.print('2.- Buscar vendedor', style='menu_vend')
    console.print('0.- Salir', style='menu_vend')
    console.print('='*30, style='menu_vend')

def menu_buscar_vend():
    console.print('='*30, style='menu_vend')
    console.print('1.- Buscar por DNI', style='menu_vend')
    console.print('2.- Buscar por nombre', style='menu_vend')
    console.print('3.- Buscar por apellido', style='menu_vend')
    console.print('0.- Salir', style='menu_vend')
    console.print('='*30, style='menu_vend')

def menu_entrada_ventas():
    console.print('=================== VENTAS ====================', style='menu_vent')
    console.print('1.- Registro de nueva venta.', style='menu_vent')
    console.print('2.- Baja de venta', style='menu_vent')
    console.print('3.- Modificación datos de la venta', style='menu_vent')
    console.print('4.- Consulta ventas', style='menu_vent')
    console.print('0.- Salir',  style='menu_vent')
    console.print('==================== UNER =====================', style='menu_vent')

def menu_estado_venta(): 
    console.print('='*40, style='menu_vent')
    console.print('Elija el estado actual de la venta', style='menu_vent')
    console.print('1.- Cobrado', style='menu_vent')
    console.print('2.- Pendiente', style='menu_vent')
    console.print('3.- En Cuotas', style='menu_vent')
    console.print('='*40, style='menu_vent')

def menu_forma_pago(): 
    console.print('='*40, style='menu_vent')
    console.print('Elija el modo de pago', style='menu_vent')
    console.print('1.- Contado', style='menu_vent')
    console.print('2.- Financiado', style='menu_vent')
    console.print('3.- En parte de pago con vehículo', style='menu_vent')
    console.print('='*40, style='menu_vent')

def menu_baja_venta():
    console.print('=========== Baja venta ==========', style='menu_vent')
    console.print('1.- Baja por ID', style='menu_vent')
    console.print('0.- Salir', style='menu_vent')
    console.print('=================================', style='menu_vent')

def menu_modifica_venta(): 
    console.print('='*50, style='menu_vent')
    console.print('1.- Ingrese el ID de la venta a modificar', style='menu_vent')
    console.print('0.- Salir', style='menu_vent')
    console.print('='*50, style='menu_vent')

def menu_entrada_consulta_vent():
    console.print('='*30, style='menu_vent')
    console.print('1.- Listado ventas', style='menu_vent')
    console.print('2.- Buscar venta', style='menu_vent')
    console.print('0.- Salir', style='menu_vent')
    console.print('='*30, style='menu_vent')

def menu_buscar_vent():
    console.print('='*30, style='menu_vent')
    console.print('1.- Buscar por patente', style='menu_vent')
    console.print('2.- Buscar por DNI', style='menu_vent')
    console.print('3.- Buscar por vendedor', style='menu_vent')
    console.print('0.- Salir', style='menu_vent')
    console.print('='*30, style='menu_vent')
    
def menu_entrada_reservas():
    console.print('================== RESERVAS ===================', style='menu_res')
    console.print('1.- Registro de nueva reserva.', style='menu_res')
    console.print('2.- Baja de reserva', style='menu_res')
    console.print('3.- Modificación datos de la reserva', style='menu_res')
    console.print('4.- Consulta reservas', style='menu_res')
    console.print('5.- Convertir reserva en venta', style='menu_res')
    console.print('0.- Salir',  style='menu_res')
    console.print('==================== UNER =====================', style='menu_res')

def menu_estado_reserva(): 
    console.print('='*40, style='menu_res')
    console.print('Elija el estado actual de la venta', style='menu_res')
    console.print('1.- Activa', style='menu_res')
    console.print('2.- Concretada', style='menu_res')
    console.print('3.- Cancelada', style='menu_res')
    console.print('='*40, style='menu_res')

def menu_baja_reserva():
    console.print('========== Baja reserva =========', style='menu_res')
    console.print('1.- Baja por ID', style='menu_res')
    console.print('0.- Salir', style='menu_res')
    console.print('=================================', style='menu_res')

def menu_modifica_reserva(): 
    console.print('='*50, style='menu_res')
    console.print('1.- Ingrese el ID de la reserva a modificar', style='menu_res')
    console.print('0.- Salir', style='menu_res')
    console.print('='*50, style='menu_res')

def menu_modifica_var_res():
    console.print('='*30, style='menu_res')
    console.print('Que elemento desea modificar?', style='menu_res')
    console.print('1.- Estado reserva', style='menu_res')
    console.print('2.- Seña', style='menu_res')
    console.print('3.- Fecha límite', style='menu_res')
    console.print('0.- Salir', style='menu_res')
    console.print('='*30, style='menu_res')

def menu_entrada_consulta_res():
    console.print('='*30, style='menu_res')
    console.print('1.- Listado reservas', style='menu_res')
    console.print('2.- Buscar reserva', style='menu_res')
    console.print('0.- Salir', style='menu_res')
    console.print('='*30, style='menu_res')

def menu_buscar_res():
    console.print('='*30, style='menu_res')
    console.print('1.- Buscar por patente', style='menu_res')
    console.print('2.- Buscar por DNI', style='menu_res')
    console.print('3.- Buscar por vendedor', style='menu_res')
    console.print('0.- Salir', style='menu_res')
    console.print('='*30, style='menu_res')