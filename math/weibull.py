"""Funciones y gráficas de la distribución Weibull (PDF, CDF, tasa de fallos)."""

from pathlib import Path

import numpy as np
import plotly.graph_objects as go
from scipy.stats import weibull_min


def _generate_time_series(eta: float, points: int = 500) -> np.ndarray:
    """Genera el vector de tiempos en horas para el análisis práctico."""
    time_points = np.linspace(0, 2.5 * eta, points)
    time_points[0] = max(eta * 1e-6, 1e-6)
    return time_points


def _generate_normalized_time_series(points: int = 500, u_min: float = 0.02) -> np.ndarray:
    """Genera el vector de tiempo normalizado t / η para trazar curvas de forma."""
    return np.linspace(u_min, 2.5, points)


def weibull_pdf(t: np.ndarray, beta: float, eta: float) -> np.ndarray:
    return weibull_min.pdf(t, beta, scale=eta)


def weibull_cdf(t: np.ndarray, beta: float, eta: float) -> np.ndarray:
    return weibull_min.cdf(t, beta, scale=eta)


def weibull_hazard(t: np.ndarray, beta: float, eta: float = 1.0) -> np.ndarray:
    """Tasa de fallos h(t) = f(t) / (1 − F(t))."""
    pdf_values = weibull_min.pdf(t, beta, scale=eta)
    survival_values = 1.0 - weibull_min.cdf(t, beta, scale=eta)
    return pdf_values / np.maximum(survival_values, 1e-12)


def _beta_label(beta: float) -> str:
    if beta < 1:
        return f"β={beta:g} (mortalidad infantil)"
    if beta == 1:
        return f"β={beta:g} (fallos aleatorios, exponencial)"
    return f"β={beta:g} (desgaste / obsolescencia)"


def _write_html(fig: go.Figure, out_path: Path) -> Path:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.write_html(str(out_path), include_plotlyjs="cdn", full_html=True)
    return out_path


def plot_pdf_by_beta(beta_values: list[float], eta: float, out_path: Path) -> Path:
    normalized_time = _generate_normalized_time_series()
    fig = go.Figure()
    for beta in beta_values:
        fig.add_trace(
            go.Scatter(
                x=normalized_time,
                y=weibull_pdf(normalized_time, beta, eta=1.0),
                mode="lines",
                name=_beta_label(beta),
            )
        )
    fig.update_layout(
        title=f"Densidad de probabilidad (PDF) — efecto de β (η = {eta:,.0f} h)",
        xaxis_title="t / η (tiempo normalizado)",
        yaxis_title="f(t) · η",
        template="plotly_white",
        legend=dict(yanchor="top", y=0.99, xanchor="left", x=0.01),
    )
    return _write_html(fig, out_path)


def plot_cdf_by_beta(
    beta_values: list[float], eta: float, target: float, out_path: Path
) -> Path:
    normalized_time = _generate_normalized_time_series()
    fig = go.Figure()
    for beta in beta_values:
        fig.add_trace(
            go.Scatter(
                x=normalized_time,
                y=weibull_cdf(normalized_time, beta, eta=1.0),
                mode="lines",
                name=_beta_label(beta),
            )
        )
    fig.add_vline(x=1.0, line_dash="dash", line_color="gray", annotation_text="t = η")
    fig.add_hline(
        y=target,
        line_dash="dot",
        line_color="gray",
        annotation_text=f"{target * 100:.1f}%",
    )
    fig.add_trace(
        go.Scatter(
            x=[1.0],
            y=[target],
            mode="markers+text",
            name="Vida característica",
            text=[f"t = η = {eta:,.0f} h<br>F(η) ≈ {target * 100:.1f}%"],
            textposition="top center",
            marker=dict(size=12, color="crimson"),
            showlegend=True,
        )
    )
    fig.update_layout(
        title=f"Función acumulada (CDF) — vida característica (η = {eta:,.0f} h)",
        xaxis_title="t / η (tiempo normalizado)",
        yaxis_title="F(t)",
        template="plotly_white",
        legend=dict(yanchor="top", y=0.99, xanchor="left", x=0.01),
    )
    return _write_html(fig, out_path)


def plot_hazard_by_beta(beta_values: list[float], eta: float, out_path: Path) -> Path:
    normalized_time = _generate_normalized_time_series()
    fig = go.Figure()
    for beta in beta_values:
        fig.add_trace(
            go.Scatter(
                x=normalized_time,
                y=weibull_hazard(normalized_time, beta, eta=1.0),
                mode="lines",
                name=_beta_label(beta),
            )
        )
    fig.update_layout(
        title=f"Tasa de fallos h(t) — función de riesgo (η = {eta:,.0f} h)",
        xaxis_title="t / η (tiempo normalizado)",
        yaxis_title="h(t) · η",
        template="plotly_white",
        legend=dict(yanchor="top", y=0.99, xanchor="left", x=0.01),
    )
    return _write_html(fig, out_path)


def plot_survival(beta: float, eta: float, out_path: Path) -> Path:
    time_points = _generate_time_series(eta)
    survival = 1.0 - weibull_cdf(time_points, beta, eta)
    fig = go.Figure(
        go.Scatter(
            x=time_points,
            y=survival,
            mode="lines",
            name=f"S(t) con β={beta:g}, η={eta:,.0f}",
            line=dict(color="teal", width=2.5),
        )
    )
    fig.update_layout(
        title="Función de supervivencia S(t) = 1 − F(t)",
        xaxis_title="Horas de uso (t)",
        yaxis_title="S(t)",
        template="plotly_white",
    )
    return _write_html(fig, out_path)
