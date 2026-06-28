"""Curva de la bañera: relación entre fases del ciclo de vida y parámetros β."""

from pathlib import Path

import plotly.graph_objects as go

from .weibull import _generate_normalized_time_series, weibull_hazard, _write_html


def plot_bath_curve(
    phases: list[tuple[float, str]],
    eta: float,
    out_path: Path,
) -> Path:
    """Muestra h(t) por fase con t/η para que se vean las tres formas típicas."""
    normalized_time = _generate_normalized_time_series()
    fig = go.Figure()

    colors = ["#e74c3c", "#3498db", "#2ecc71"]
    for i, ((beta, label), color) in enumerate(zip(phases, colors)):
        h = weibull_hazard(normalized_time, beta, eta=1.0)
        fig.add_trace(
            go.Scatter(
                x=normalized_time,
                y=h,
                mode="lines",
                name=f"β={beta:g} — {label}",
                line=dict(color=color, width=2.5),
            )
        )
        mid_idx = int(len(normalized_time) * (0.2 + 0.25 * i))
        fig.add_annotation(
            x=normalized_time[mid_idx],
            y=h[mid_idx],
            text=label,
            showarrow=True,
            arrowhead=2,
            ax=40,
            ay=-40,
            font=dict(size=11),
        )

    fig.update_layout(
        title=(
            "Curva de la bañera — etapas del ciclo de vida (Weibull) "
            f"(η = {eta:,.0f} h)"
        ),
        xaxis_title="t / η (tiempo normalizado)",
        yaxis_title="h(t) · η",
        template="plotly_white",
        legend=dict(yanchor="top", y=0.99, xanchor="right", x=0.99),
    )
    return _write_html(fig, out_path)
