"""Datasets 2D de juguete, escalados para usarse como ángulos de rotación."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from sklearn.datasets import make_circles, make_moons
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import MinMaxScaler

ANGLE_RANGE = (-np.pi, np.pi)


@dataclass
class Dataset:
    X_train: np.ndarray
    X_test: np.ndarray
    y_train: np.ndarray
    y_test: np.ndarray
    name: str


def load_dataset(
    name: str = "moons",
    n_samples: int = 200,
    noise: float = 0.1,
    test_size: float = 0.3,
    seed: int = 42,
) -> Dataset:
    """Genera *two moons* o *circles*, escala cada feature a [-π, π] y separa train/test.

    El escalado importa: los datos se cargan en el circuito como **ángulos**, y
    un ángulo solo tiene sentido módulo 2π.
    """
    if name == "moons":
        X, y = make_moons(n_samples=n_samples, noise=noise, random_state=seed)
    elif name == "circles":
        X, y = make_circles(n_samples=n_samples, noise=noise, factor=0.5, random_state=seed)
    else:
        raise ValueError(f"Dataset desconocido: {name!r} (usa 'moons' o 'circles')")

    X_tr, X_te, y_tr, y_te = train_test_split(
        X, y, test_size=test_size, random_state=seed, stratify=y
    )
    # Ajustar el escalador solo con train evita filtrar información de test.
    scaler = MinMaxScaler(feature_range=ANGLE_RANGE).fit(X_tr)
    return Dataset(
        X_train=scaler.transform(X_tr),
        X_test=np.clip(scaler.transform(X_te), *ANGLE_RANGE),
        y_train=y_tr.astype(int),
        y_test=y_te.astype(int),
        name=name,
    )
