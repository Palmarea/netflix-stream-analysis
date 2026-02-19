# Netflix Streaming Analytics

Profundizaje en proyetco de análisis de datos del catálogo de Netflix: desde la limpieza de datos hasta la automatización con Power Apps.

## Dataset
- **8,807 registros** | 12 columnas originales | 16 columnas limpias
- Fuente: Catálogo Netflix (títulos hasta 2021)
- 6,131 películas (69.6%) | 2,676 series (30.4%)
- 123 países | 42 géneros únicos

## Stack Tecnológico
| Herramienta | Uso |
|---|---|
| Apple Numbers | Limpieza manual de datos |
| MySQL 9.5 | Base de datos normalizada (3NF) |
| Python 3 (pandas) | ETL pipeline |
| Excel + VBA | Reporte con tablas dinámicas y macro |
| Power BI | Dashboard interactivo |
| Power Apps | Aplicación Canvas conectada a datos |
| Power Automate | Flujo de envío de correo automático |

## Estructura del Repositorio
```
├── netflix_clean.csv               # Dataset limpio (8,807 registros)
├── netflixbd.sql                   # Script DDL para MySQL (5 tablas)
├── etl_netflix.py                  # Pipeline ETL en Python
├── netflix_cleanexcel.xlsx         # Datos en Excel
├── netflix_cleanexcelMACRO.xlsm    # Reporte con pivots + macro VBA
├── dashboard_netflix.pbix          # Dashboard Power BI (2 páginas)
├── Screenshot 2026-02-19 at 6.43.53 AM  # Power Apps - Galería
├── Screenshot 2026-02-19 at 6.44.52 AM  # Power Apps - Patch/Botón
└── Screenshot 2026-02-19 at 6.46.29 AM  # Power Automate - Flujo
```

## Pipeline ETL
```
Numbers (limpieza) → CSV → Python (transform + normalize) → MySQL (5 tablas)
```
El script `etl_netflix.py` realiza:
1. Lectura del CSV limpio
2. Reporte de calidad de datos
3. Parsing de fechas y cálculo de month_added
4. Relleno de nulos (director/cast/country → Unknown, rating → Unrated)
5. Normalización de géneros y países (split multi-valor)
6. Inserción en MySQL con verificación de conteos

## Hallazgos Clave
- **Crecimiento explosivo 2015-2019**: +423% en un año (2015→2016)
- **Desaceleración desde 2020**: -6.8% (2020) y -20.3% (2021)
- **67% de series tienen 1 sola temporada**: Alta tasa de cancelación
- **EE.UU. domina** con 42% del catálogo; India es 2do con 12%
- **60.9% es contenido para adultos** (TV-MA + R)
- **Julio y diciembre** son los meses con más lanzamientos

## Cómo Ejecutar

### Requisitos
- MySQL 9.5+
- Python 3.x con pandas y mysql-connector-python

### Pasos
```bash
# 1. Crear la base de datos
mysql -u root -p < sql/create_netflixbd.sql

# 2. Configurar entorno Python
python3 -m venv netflix_env
source netflix_env/bin/activate
pip install pandas mysql-connector-python

# 3. Ejecutar ETL (editar contraseña en el script)
python3 python/etl_netflix.py
```

## Power Apps
Aplicación Canvas conectada a Excel en OneDrive con:
- Galería filtrada por `Status = "Activo"`
- Botón con `Patch()` para guardar registros
- Integración con Power Automate para envío de correo
