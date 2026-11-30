# Gestor d'incidencies

Projecte base del modul `0488 - Desenvolupament d'interficies`.

Aquest projecte defineix una aplicacio d'escriptori en Python amb PySide6 per gestionar incidencies: alta, edicio, cerca, filtres, canvi d'estat i persistencia local en JSON. La intencio docent es tenir una base comuna, completa i ampliable per tots els RA del curs.

## Funcionalitats

- Llistat d'incidencies en taula.
- Alta i edicio amb validacio basica.
- Cerca per text, estat i prioritat.
- Canvi rapid d'estat a `tancada`.
- Eliminacio amb confirmacio.
- Panell de detall de la incidencia seleccionada.
- Component visual reutilitzable `BadgeEstatIncidencia` per mostrar estats d'incidencia.
- Persistencia local en `gestor_incidencies/data/incidents.json`.
- Dades inicials en `gestor_incidencies/resources/incidents_seed.json`.
- Proves unitarias de domini, repositori i servei sense dependencia de GUI.
- Proves GUI del component visual amb `pytest-qt`.

## Pila tecnica

- Python 3.10
- PySide6
- JSON local com a persistencia minima
- `unittest` per proves de la part no visual
- `pytest` i `pytest-qt` per proves GUI de components

## Posada en marxa

```powershell
python -m venv .venv
.\.venv\Scripts\activate
python -m pip install -r requirements.txt
cd gestor_incidencies
python main.py
```

## Proves

```powershell
cd gestor_incidencies
python -m unittest discover -s tests -t ..
$env:QT_QPA_PLATFORM='offscreen'; python -m pytest tests/test_badge_estat_incidencia.py -q -p no:cacheprovider
```c

## Component RA3

El projecte inclou una base executable per RA3:

```text
gestor_incidencies/ui/components/
  badge_estat_incidencia.py
gestor_incidencies/tests/
  test_badge_estat_incidencia.py
```

`BadgeEstatIncidencia` es un component PySide6 petit i reutilitzable. Mostra l'estat d'una incidencia, te estat per defecte, exposa `get_estat()` i `set_estat()`, actualitza el text i estil visual, i emet senyals quan canvia l'estat o quan l'usuari hi fa clic.

## Relacio amb els RA

| RA | Us inicial del projecte |
| --- | --- |
| RA1 | Analisi de components, estructura de finestres, widgets, esdeveniments i projecte PySide6. |
| RA2 | Possible ampliacio amb captura multimedia o reconeixement com a funcionalitat complementaria, sense fer-la obligatoria. |
| RA3 | Component visual `BadgeEstatIncidencia`, API minima, senyals i proves GUI amb `pytest-qt`. |
| RA4 | Prototip navegable previ en Figma i revisio d'usabilitat sobre el flux d'incidencies. |
| RA5 | Exportacio d'informes amb Jupyter, pandas i matplotlib a partir del JSON d'incidencies. |
| RA6 | Documentacio tecnica i publicacio amb MkDocs Material. |
| RA7 | Empaquetat amb PyInstaller. |
| RA8 | Revisio de qualitat, accessibilitat, proves, manteniment i GitHub. |

## Notes d'autoria

El codi es propi del curs. Les aplicacions reals conegudes nomes s'utilitzen com a exemples d'analisi conceptual d'interficie i experiencia d'usuari.
