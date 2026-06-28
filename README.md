# Proyecto final — Distribución Weibull

Análisis de confiabilidad y gráficas interactivas (HTML) para el trabajo de Estadística en Ingeniería de Sistemas.

## Requisitos

- Python ≥ 3.11
- [uv](https://github.com/astral-sh/uv) (recomendado) o entorno virtual con las dependencias de `pyproject.toml`

## Configuración

Copia las variables de ejemplo y ajusta si es necesario:

```bash
cp .env.example .env
```

Parámetros principales:

| Variable | Descripción |
|----------|-------------|
| `WEIBULL_BETA1/2/3` | Valores de β para comparar PDF, CDF y hazard |
| `WEIBULL_ETA` | Escala η (horas) |
| `WEIBULL_TARGET` | Probabilidad en η (63.2%) |
| `BATH_CURVE_*` | β por fase de la curva de la bañera |
| `CDF_BETHA`, `CDF_N`, `CDF_T`, `CDF_TARGET` | Caso del clúster de servidores |

## Generar gráficas

```bash
uv sync
uv run python main.py
```

Salida en `output/html/`:

| Archivo | Contenido |
|---------|-----------|
| `weibull_pdf.html` | PDF para β = 0.5, 1.0, 2.0 (eje **t/η**, formas visibles) |
| `weibull_cdf.html` | CDF con marca 63.2% en **t = η** |
| `weibull_hazard.html` | Tasa de fallos h(t) (eje **t/η**) |
| `bath_curve.html` | Curva de la bañera: h decreciente / constante / creciente |
| `cluster_cdf.html` | Caso práctico: fallo antes de 50 000 h |
| `survival.html` | Función de supervivencia S(t) |

Abre cualquier `.html` en el navegador para capturas del video o exploración interactiva.

## Estructura del código

Módulos en `math/` (cargados como paquete `weibull_math` en `main.py` para no colisionar con el módulo estándar `math`):

- `math/config.py` — carga de `.env`
- `math/weibull.py` — PDF, CDF, hazard y gráficas comparativas
- `math/bath.py` — curva de la bañera
- `math/cdf.py` — caso del clúster

Referencia adicional: `ipynb/codigo_distribucion_de_weibull.ipynb`.
