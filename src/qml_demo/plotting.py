"""Gráficos: fronteras de decisión y comparativas."""

from __future__ import annotations

from typing import Callable

import matplotlib.pyplot as plt
import numpy as np
from cycler import cycler
from matplotlib.colors import LinearSegmentedColormap

# Paleta compartida con la presentación (slides): azul petróleo ↔ naranja (apta para daltonismo)
INK, PAPER, CARD = "#0F1A2E", "#F5F3EE", "#FDFCF9"
TEAL, ORANGE, NAVY, VIOLET = "#0E7C8A", "#E07A1F", "#1F3B73", "#8A5CB8"
CMAP = LinearSegmentedColormap.from_list("qml", [TEAL, "#CFE6E8", CARD, "#F6D9BC", ORANGE])
SEQ = LinearSegmentedColormap.from_list("qml_seq", [CARD, "#9FD0D6", TEAL, INK])


def apply_style() -> None:
    """Estilo único para todas las figuras del proyecto."""
    plt.rcParams.update({
        "figure.facecolor": CARD, "axes.facecolor": CARD, "savefig.facecolor": CARD,
        "axes.edgecolor": "#B9B4A8", "axes.labelcolor": INK, "text.color": INK,
        "xtick.color": "#46536A", "ytick.color": "#46536A",
        "axes.spines.top": False, "axes.spines.right": False,
        "axes.prop_cycle": cycler(color=[TEAL, ORANGE, NAVY, VIOLET]),
        "axes.titleweight": "semibold", "axes.titlesize": 12, "font.size": 11,
        "lines.linewidth": 2.2, "legend.frameon": False, "axes.grid": False,
    })


apply_style()


def make_grid(n: int = 60, lim: float = np.pi) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Grilla n×n sobre [-lim, lim]². Devuelve (xx, yy, puntos de forma (n², 2))."""
    axis = np.linspace(-lim, lim, n)
    xx, yy = np.meshgrid(axis, axis)
    return xx, yy, np.c_[xx.ravel(), yy.ravel()]


def plot_decision_boundary(
    ax: plt.Axes,
    predict_fn: Callable[[np.ndarray], np.ndarray],
    X: np.ndarray,
    y: np.ndarray,
    title: str = "",
    grid: int = 60,
) -> None:
    """Pinta la región de decisión de ``predict_fn`` y los puntos (X, y).

    ``predict_fn`` recibe un arreglo (m, 2) y devuelve un valor continuo
    (probabilidad o puntaje) o la etiqueta de cada punto.
    """
    xx, yy, pts = make_grid(grid)
    zz = np.asarray(predict_fn(pts), dtype=float).reshape(xx.shape)
    ax.contourf(xx, yy, zz, levels=20, cmap=CMAP, alpha=0.6)
    ax.contour(xx, yy, zz, levels=[0.5], colors=INK, linewidths=1.4)
    ax.scatter(X[:, 0], X[:, 1], c=y, cmap=CMAP, edgecolors=INK, linewidths=0.6, s=22)
    ax.set_title(title, fontsize=10)
    ax.set_xticks([])
    ax.set_yticks([])


def comparison_grid(panels: list[tuple[str, Callable]], X, y, ncols: int = 3, grid: int = 60):
    """Varios paneles de frontera de decisión lado a lado (Acto 2 de la demo)."""
    nrows = int(np.ceil(len(panels) / ncols))
    fig, axes = plt.subplots(nrows, ncols, figsize=(4 * ncols, 4 * nrows), squeeze=False)
    for ax, (title, fn) in zip(axes.ravel(), panels):
        plot_decision_boundary(ax, fn, X, y, title, grid)
    for ax in axes.ravel()[len(panels):]:
        ax.axis("off")
    fig.tight_layout()
    return fig
