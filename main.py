

import importlib.util
import sys
from pathlib import Path

_PKG = "weibull_math"
_ROOT = Path(__file__).resolve().parent
_MATH_DIR = _ROOT / "math"


def _load_package() -> None:
    if _PKG in sys.modules:
        return
    init_spec = importlib.util.spec_from_file_location(
        _PKG,
        _MATH_DIR / "__init__.py",
        submodule_search_locations=[str(_MATH_DIR)],
    )
    pkg = importlib.util.module_from_spec(init_spec)
    sys.modules[_PKG] = pkg
    init_spec.loader.exec_module(pkg)

    for name in ("weibull", "config", "bath", "cdf"):
        spec = importlib.util.spec_from_file_location(
            f"{_PKG}.{name}",
            _MATH_DIR / f"{name}.py",
            submodule_search_locations=[str(_MATH_DIR)],
        )
        mod = importlib.util.module_from_spec(spec)
        sys.modules[f"{_PKG}.{name}"] = mod
        spec.loader.exec_module(mod)


_load_package()

from weibull_math.bath import plot_bath_curve
from weibull_math.cdf import plot_failure_cdf
from weibull_math.config import load_config
from weibull_math.weibull import (
    plot_cdf_by_beta,
    plot_hazard_by_beta,
    plot_pdf_by_beta,
    plot_survival,
)


def main() -> None:
    cfg = load_config()
    output_dir = cfg.output_dir
    output_dir.mkdir(parents=True, exist_ok=True)

    print("Generando gráficas Weibull en HTML...")
    print(f"Directorio de salida: {output_dir.resolve()}\n")

    generated_files = [
        plot_pdf_by_beta(cfg.beta_values, cfg.eta, output_dir / "weibull_pdf.html"),
        plot_cdf_by_beta(cfg.beta_values, cfg.eta, cfg.reference_cdf_level, output_dir / "weibull_cdf.html"),
        plot_hazard_by_beta(cfg.beta_values, cfg.eta, output_dir / "weibull_hazard.html"),
        plot_bath_curve(cfg.bath_betas, cfg.eta, output_dir / "bath_curve.html"),
        plot_survival(cfg.cluster_beta, cfg.cluster_eta, output_dir / "survival.html"),
    ]

    failure_prob, cluster_path = plot_failure_cdf(
        cfg.cluster_beta,
        cfg.cluster_eta,
        cfg.cluster_time,
        output_dir / "cluster_cdf.html",
    )
    generated_files.append(cluster_path)

    print(
        f"Caso práctico — probabilidad de fallo antes de {cfg.cluster_time:,.0f} h = {failure_prob:.4f} "
        f"(objetivo: {cfg.cluster_target:.4f})"
    )
    diff = abs(failure_prob - cfg.cluster_target)
    if diff > 0.001:
        print(f"  Advertencia: diferencia con CDF_TARGET = {diff:.6f}")
    else:
        print("  Validación OK (±0.001)")

    print("\nArchivos generados:")
    for path in generated_files:
        print(f"  - {path}")


if __name__ == "__main__":
    main()
