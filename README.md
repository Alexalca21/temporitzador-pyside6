## Gestor de incidencias
## Proyecto base del modulo 0488 - Desarrollo de interfaces.

Aplicacion de escritorio en Python y PySide6 para gestionar incidencias: creacion, edicion, busqueda, filtros, cambio de estado y persistencia local en JSON.
Funcionalidades

  - Listado de incidencias en una tabla.
  - Creacion de incidencias mediante un formulario.
  - Edicion de incidencias con sus datos cargados en el formulario.
  - Busqueda por texto y filtros por estado y prioridad.
  - Limpieza de filtros y actualizacion del listado.
  - Cierre y eliminacion de incidencias desde el menu Mas. La eliminacion pide confirmacion.
  - Panel de resumen de la incidencia seleccionada.
  - Persistencia local en JSON.
  - Componente visual reutilizable BadgeEstatIncidencia.

## Cambios realizados y trabajo en grupo.

Hemos descargado los .ui que nos paso el profesor y los cambiamos por los disenos propios que habiamos preparado en la primera actividad.
El trabajo lo repartimos entre los tres: Alex se encargo del desarrollo de la ventana principal, Juan se encargue del desarrollo de la ventana de incidencia y Zuhair se encargo de unir las ventanas con el resto del programa para que funcionaran correctamente.

Despues conectamos los disenos con la logica del gestor. Al crear una incidencia se abre el formulario vacio y, al editarla, aparecen sus datos. Tambien conectamos los controles de la ventana principal con las acciones correspondientes.

## Ventanas de la aplicacion

- gestor_incidencies/ui/main_window.ui: diseno de la ventana principal.
- gestor_incidencies/ui/incident_dialog.ui: diseno del formulario de incidencia.
- gestor_incidencies/ui/ui_main_window.py y gestor_incidencies/ui/ui_incident_dialog.py (son diseños que se generan apartir de los .ui)

Si se modifica un archivo .ui, hay que volver a generar su archivo Python con pyside6-uic.

## Persistencia y datos

- Datos de trabajo: gestor_incidencies/data/incidents.json.
- Datos iniciales: gestor_incidencies/resources/incidents_seed.json.

## Pila tecnica

- Python 3.
- PySide6 para la interfaz grafica.
- JSON para la persistencia local.
- unittest, pytest y pytest-qt para las pruebas incluidas en el proyecto.

## Puesta en marcha

Ejecutar desde la carpeta raiz del proyecto:

python -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.\.venv\Scripts\Activate.ps1
python -m pip install -r .\gestor_incidencies\requirements.txt
python -m gestor_incidencies.main

## Regenerar las interfaces
Despues de modificar un archivo .ui, ejecutar desde la carpeta raiz con el entorno virtual activado:

pyside6-uic .\gestor_incidencies\ui\main_window.ui -o .\gestor_incidencies\ui\ui_main_window.py
pyside6-uic .\gestor_incidencies\ui\incident_dialog.ui -o .\gestor_incidencies\ui\ui_incident_dialog.py

## Pruebas

Para ejecutar las pruebas de la parte no visual:
python -m unittest discover -s .\gestor_incidencies\tests -t .

Para ejecutar la prueba del componente visual en modo sin pantalla:

$env:QT_QPA_PLATFORM='offscreen'
python -m pytest .\gestor_incidencies\tests\test_badge_estat_incidencia.py -q -p no:cacheprovider

## Componente RA3

El proyecto incluye el componente reutilizable BadgeEstatIncidencia en gestor_incidencies/ui/components/. Muestra el estado de una incidencia y permite consultarlo y actualizarlo mediante get_estat() y set_estat(). El componente tambien dispone de pruebas GUI con pytest-qt.

## Relacion con los RA

RA	Uso del proyecto
RA1	Construccion de la interfaz con PySide6, widgets y conexion de eventos.
RA2	Posibles ampliaciones con funciones complementarias.
RA3	Componente visual reutilizable BadgeEstatIncidencia y pruebas GUI.
RA4	Adaptacion de los disenos de la primera actividad a las ventanas funcionales del gestor.
RA5	Posible exportacion de informes a partir de los datos guardados en JSON.
RA6	Documentacion tecnica del proyecto.
RA7	Posible empaquetado de la aplicacion con PyInstaller.
RA8	Revision del funcionamiento, pruebas, mantenimiento y uso de GitHub.

## Autoria

El proyecto se realizo en grupo. Alex desarrollo la ventana principal, yo desarrolle la ventana de incidencia y Zuhair se encargo de integrar las ventanas con el resto del programa.