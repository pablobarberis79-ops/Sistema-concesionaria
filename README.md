# 🚗 Sistema Concesionaria 2.0

Sistema integral de gestión para concesionarias desarrollado en Python, con persistencia de datos en formato JSON y arquitectura    modular. Diseñado para administrar de manera eficiente el stock de vehículos, clientes, equipo de ventas, reservas y transacciones de venta.

---

## 📌 Características Principales

* **Gestión de Stock de Vehículos (`stock_autos`):** Altas, bajas lógicas/físicas, modificación de unidades, listados y filtros avanzados.
* **Administración de Clientes (`clientes`):** Registro y consulta de clientes, historial de interacciones y validación de datos.
* **Gestión de Vendedores (`vendedores`):** Seguimiento del personal de ventas, asignación de operaciones y métricas de desempeño.
* **Módulo de Reservas (`reservas`):** Creación, cancelación y control de estado de reservas asociadas a vehículos y clientes.
* **Módulo de Ventas (`ventas`):** Procesamiento de operaciones de venta directa y conversión de reservas a ventas concretadas.
* **Relaciones e Interconexión (`cruce_modulo`):** Validación cruzada de datos entre entidades (ej. asociar la venta de un auto disponible a un cliente registrado a través de un vendedor activo).
* **Persistencia Integrada (`base_datos`):** Guardado automático y actualización en archivos JSON independientes.

---

## 🏗️ Estructura del Proyecto

El código está organizado en paquetes independientes respetando el principio de separación de responsabilidades:

```text
Sistema concesionaria 2.0/
├── Concesionaria.py            # Punto de entrada principal a la aplicación
├── requirements.txt            # Dependencias del proyecto
├── base_datos/                 # Persistencia en archivos JSON
│   ├── clientes.json
│   ├── reservas.json
│   ├── stock-autos.json
│   ├── vendedores.json
│   └── ventas.json
├── menu_principal/             # Menú raíz de navegación
├── utilidades/                 # Funciones auxiliares generales
│   ├── archivo.py              # Manejo de lectura y escritura JSON
│   ├── constantes.py           # Configuración global y constantes
│   ├── mensaje_menu.py         # Formateo de interfaz en consola
│   └── validaciones.py          # Validaciones de entrada de datos
├── clientes/                   # Lógica de negocio y consultas de Clientes
├── vendedores/                 # Lógica de negocio y consultas de Vendedores
├── stock_autos/                # Lógica de negocio y consultas de Vehículos
├── reservas/                   # Lógica de negocio de Reservas
└── ventas/                     # Lógica de negocio de Ventas
```

---

## 🛠️ Tecnologías y Requisitos

* **Lenguaje:** Python 3.10+

* **Persistencia:** Archivos JSON estructurados

* **Dependencias:** Ver `requirements.txt`

---

## 🚀 Instalación y Ejecución

1. Clonar el repositorio:

```Bash
git clone https://github.com/pablobarberis79-ops/Sistema-concesionaria.git
```
 
2. Crear y activar un entorno virtual (Opcional recomendado):

```Bash
python -m venv venv

# En Windows:
venv\Scripts\activate

# En Linux/Mac:
source venv/bin/activate
```

3. Instalar dependencias:

```Bash
pip install -r requirements.txt
```

4. Ejecutar el proyecto

```Bash
python Concesionaria.py
```

---

## 💻 Aspectos Destacados de Diseño

* **Arquitectura Modular:** Cada dominio del sistema cuenta con sus propias constantes, consultas, manejadores y lógica de cruzamiento de módulos (cruce_modulo.py).

* **Bajas Lógicas:** Preservación de integridad referencial e historial de operaciones sin pérdida de datos.

* **Control de Errores y Validaciones:** Manejo robusto de entradas por consola para prevenir fallos durante el flujo de usuario.

---

## 👤 Autor

* Desarrollado por **Pablo Barberis** como versión optimizada y reestructurada del proyecto integrador de programación.
  