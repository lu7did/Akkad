# fics_uci.py v0.2.34 — límites de Elo del rival

Base exclusiva: `akkad(20261230-164814).zip`
SHA-256: `e263bcc4267dc46fdfd73a6ef7dca129272164fda5132536ea960470ca24476c`.
Versión anterior: 0.2.33.

## Instalación

Extraer los archivos del ZIP **dentro de la raíz del proyecto Akkad**.
Las rutas del ZIP empiezan por `fics-uci/`, no por `akkad/`.
El parche sustituye `src/fics_uci.py` y `etc/config.yml` dentro de fics-uci,
y agrega documentación y pruebas. Si se personalizó config.yml después de
la línea de base, conservar los valores locales y agregar sólo las claves
indicadas a continuación. Los demás archivos config_*.yml no se modifican.

## Configuración

Ambos límites son opcionales e independientes. Por ejemplo:

```yaml
ELO_MIN: 1200
ELO_MAX: 1800
```

O por línea de comandos, desde Akkad:

```powershell
python fics-uci/src/fics_uci.py --config fics-uci/etc/config.yml --ELO_MIN 1200 --ELO_MAX 1800
```

Se admiten también `--elo-min` y `--elo-max`, y las variantes
`--elo_min` y `--elo_max`. La CLI prevalece sobre YAML.
Ausencia de la clave o valor YAML `null` significa que ese límite no existe.
Los valores deben ser enteros no negativos. Si se especifican ambos, se exige
ELO_MIN <= ELO_MAX. Ambos extremos están incluidos.

## Comportamiento

* Desafíos entrantes: se rechazan Elo conocidos fuera del rango.
* Ofertas de rivales (seek estructurado y textual): no se seleccionan ni envían
  desafíos directos match a rivales cuyo Elo conocido está fuera del rango.
* Al recibir readyok se revalida el Elo de desafíos y ofertas pendientes.
* Si Elo es desconocido (ausente, ++++, ----, Unr, 0P u otro valor no numérico
  según el parser existente), sólo aplican las restricciones previas.
* Elo provisional positivo (por ejemplo 1450P) se interpreta como 1450,
  de acuerdo con el parser de la línea de base.
* No cambia el significado de ratedonly, rated, unrated, repeat, throtle,
  no-accept ni no-request. Los límites no cambian la selección de tipos
  de partida ni la política de tablas.
* La telemetría de arranque informa ambos límites y la de filtrado muestra
  el Elo y el límite infringido.

## Validación

```powershell
python fics-uci/tests/test_elo_range_v0234.py
```

15 pruebas unitarias (incluyendo múltiples subcasos) pasaron sin conectarse
a FICS. Las pruebas simulan el transporte y el motor UCI. PyYAML está
disponible en el entorno de pruebas; no se requirió python-chess para las
pruebas específicas. No se realizó prueba de integración en vivo ni se
ejecutó la suite pytest histórica (pytest no está instalado).
