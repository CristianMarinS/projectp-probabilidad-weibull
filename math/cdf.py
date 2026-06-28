"""Caso práctico: probabilidad de fallo del clúster de servidores."""

from pathlib import Path

import plotly.graph_objects as go

from .weibull import _generate_time_series, weibull_cdf, _write_html


def failure_probability_by_time(beta: float, eta: float, t_eval: float) -> float:
    import numpy as np

    return float(weibull_cdf(np.array([t_eval]), beta, eta)[0])


def plot_failure_cdf(
    beta: float,
    eta: float,
    t_eval: float,
    out_path: Path,
) -> tuple[float, Path]:
    failure_prob = failure_probability_by_time(beta, eta, t_eval)
    time_points = _generate_time_series(eta)
    cdf_values = weibull_cdf(time_points, beta, eta)

    fig = go.Figure(
        go.Scatter(
            x=time_points,
            y=cdf_values,
            mode="lines",
            name=f"F(t) — β={beta:g}, η={eta:,.0f} h",
            line=dict(color="navy", width=2.5),
        )
    )
    fig.add_vline(
        x=t_eval,
        line_dash="dash",
        line_color="green",
        annotation_text=f"t = {t_eval:,.0f} h",
    )
    fig.add_annotation(
        x=t_eval,
        y=failure_prob,
        text=(
            f"<b>Probabilidad de fallo antes de {t_eval:,.0f} h</b><br>"
            f"{failure_prob * 100:.2f}%"
        ),
        showarrow=True,
        arrowhead=2,
        ax=-80,
        ay=-60,
        bgcolor="rgba(255,255,200,0.9)",
        bordercolor="green",
        font=dict(size=13),
    )
    fig.update_layout(
        title="Confiabilidad del clúster — CDF Weibull (desgaste)",
        xaxis_title="Horas de uso (t)",
        yaxis_title="F(t) — probabilidad acumulada de fallo",
        template="plotly_white",
    )
    return failure_prob, _write_html(fig, out_path)
