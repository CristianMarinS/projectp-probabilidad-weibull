"""Carga de parámetros desde .env para gráficas Weibull."""

from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv
import os


def _float(key: str, default: float) -> float:
    value = os.getenv(key)
    if value is None:
        return default
    return float(value)


@dataclass(frozen=True)
class WeibullConfig:
    beta_start: float
    beta_random: float
    beta_wear: float
    eta: float
    reference_cdf_level: float
    bath_start: float
    bath_stable: float
    bath_end: float
    cluster_beta: float
    cluster_eta: float
    cluster_time: float
    cluster_target: float
    output_dir: Path

    @property
    def beta_values(self) -> list[float]:
        return [self.beta_start, self.beta_random, self.beta_wear]

    @property
    def bath_betas(self) -> list[tuple[float, str]]:
        return [
            (self.bath_start, "Mortalidad infantil / inicio"),
            (self.bath_stable, "Fallos aleatorios / estabilidad"),
            (self.bath_end, "Desgaste / agotamiento"),
        ]


def load_config(env_path: Path | None = None, output_dir: Path | None = None) -> WeibullConfig:
    root = Path(__file__).resolve().parent.parent
    load_dotenv(env_path or root / ".env")

    return WeibullConfig(
        beta_start=_float("WEIBULL_BETA1", 0.5),
        beta_random=_float("WEIBULL_BETA2", 1.0),
        beta_wear=_float("WEIBULL_BETA3", 2.0),
        eta=_float("WEIBULL_ETA", _float("CDF_N", 80000)),
        reference_cdf_level=_float("WEIBULL_TARGET", 0.632),
        bath_start=_float("BATH_CURVE_START", 0.5),
        bath_stable=_float("BATH_CURVE_STABLE", 1.0),
        bath_end=_float("BATH_CURVE_END", 2.0),
        cluster_beta=_float("CDF_BETHA", 2.0),
        cluster_eta=_float("CDF_N", 80000),
        cluster_time=_float("CDF_T", 50000),
        cluster_target=_float("CDF_TARGET", 0.3234),
        output_dir=output_dir or root / "output" / "html",
    )
