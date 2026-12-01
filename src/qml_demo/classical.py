"""Modelos clásicos de referencia (la "Etapa 2: referencia clásica" de las propuestas)."""

from __future__ import annotations

from sklearn.linear_model import LogisticRegression
from sklearn.neural_network import MLPClassifier
from sklearn.svm import SVC


def baselines(seed: int = 42) -> dict:
    """Tres modelos clásicos de complejidad creciente."""
    return {
        "Regresión logística": LogisticRegression(),  # frontera lineal
        "SVM (RBF)": SVC(kernel="rbf", gamma="scale"),  # kernel clásico
        "MLP (16-16)": MLPClassifier(
            hidden_layer_sizes=(16, 16), max_iter=2000, random_state=seed
        ),  # red neuronal pequeña
    }


def fit_and_score(models: dict, X_train, y_train, X_test, y_test) -> dict[str, float]:
    """Entrena cada modelo y devuelve su accuracy en test."""
    scores = {}
    for name, model in models.items():
        model.fit(X_train, y_train)
        scores[name] = float(model.score(X_test, y_test))
    return scores
