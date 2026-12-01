"""Modelos cuánticos: clasificador VQC con re-uploading (1 qubit) y kernel cuántico.

Se usan dos simuladores que deben coincidir (lo verifican los tests):

* ``expectation_z_qiskit``: referencia "oficial" con ``qiskit.quantum_info.Statevector``.
* ``expectation_z``: la misma cuenta escrita con matrices 2×2 de NumPy, vectorizada
  sobre todos los puntos. Es ~1000 veces más rápida y se usa para entrenar.
  Muestra que un qubit es solo álgebra lineal en ℂ² (libro §2 y §5).
"""

from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import Pauli, Statevector
from scipy.optimize import minimize

from .circuits import bind, n_params, reuploading_circuit

# --------------------------------------------------------------------------- #
# 1. Simulación del clasificador de 1 qubit
# --------------------------------------------------------------------------- #


def _rz(a: np.ndarray) -> np.ndarray:
    """Rz(a) = diag(e^{-ia/2}, e^{ia/2}), apilado para un arreglo de ángulos: (N, 2, 2)."""
    a = np.atleast_1d(a).astype(float)
    out = np.zeros((a.size, 2, 2), dtype=complex)
    out[:, 0, 0] = np.exp(-0.5j * a)
    out[:, 1, 1] = np.exp(0.5j * a)
    return out


def _ry(a: np.ndarray) -> np.ndarray:
    """Ry(a) = [[cos a/2, −sin a/2], [sin a/2, cos a/2]], apilado: (N, 2, 2)."""
    a = np.atleast_1d(a).astype(float)
    c, s = np.cos(a / 2), np.sin(a / 2)
    return np.stack([np.stack([c, -s], -1), np.stack([s, c], -1)], -2).astype(complex)


def _apply(gates: np.ndarray, psi: np.ndarray) -> np.ndarray:
    """Aplica una compuerta por punto (o una sola compuerta compartida) a los estados (N, 2)."""
    if gates.shape[0] == 1:
        return psi @ gates[0].T
    return np.einsum("nij,nj->ni", gates, psi)


def expectation_z(X: np.ndarray, theta: np.ndarray) -> np.ndarray:
    """⟨Z⟩ del clasificador de re-uploading para cada fila de X (NumPy, rápido).

    ``theta`` tiene forma (L+1, 3) o es un vector plano de largo 3(L+1).
    Devuelve un arreglo (N,) con valores en [−1, 1].
    """
    X = np.atleast_2d(X)
    theta = np.asarray(theta, dtype=float).reshape(-1, 3)
    psi = np.zeros((X.shape[0], 2), dtype=complex)
    psi[:, 0] = 1.0  # |0⟩

    def w(layer):
        t = theta[layer]
        return _rz(t[2]) @ _ry(t[1]) @ _rz(t[0])  # se aplica Rz(t0), luego Ry(t1), luego Rz(t2)

    psi = _apply(w(0), psi)
    for layer in range(1, theta.shape[0]):
        psi = _apply(_ry(X[:, 0]), psi)  # S(x): codificación
        psi = _apply(_rz(X[:, 1]), psi)
        psi = _apply(w(layer), psi)

    p0 = np.abs(psi[:, 0]) ** 2
    return 2 * p0 - 1  # ⟨Z⟩ = P(0) − P(1)


def expectation_z_qiskit(X: np.ndarray, theta: np.ndarray) -> np.ndarray:
    """Igual que ``expectation_z``, pero simulando el circuito de Qiskit (lento, de referencia)."""
    theta = np.asarray(theta, dtype=float).reshape(-1, 3)
    qc = reuploading_circuit(n_layers=theta.shape[0] - 1)
    out = []
    for x in np.atleast_2d(X):
        sv = Statevector.from_instruction(bind(qc, x, theta))
        out.append(float(sv.expectation_value(Pauli("Z")).real))
    return np.array(out)


def parameter_shift_grad(X: np.ndarray, theta: np.ndarray) -> np.ndarray:
    """Gradiente exacto de ⟨Z⟩ respecto de cada θ_k por la regla parameter-shift.

        ∂⟨Z⟩/∂θ_k = ½ [ ⟨Z⟩(θ + π/2·e_k) − ⟨Z⟩(θ − π/2·e_k) ]

    Requiere **2 evaluaciones del circuito por parámetro**: esta es la forma en que
    se calcula el gradiente en una QPU real. Devuelve una matriz (N, P).
    """
    flat = np.asarray(theta, dtype=float).ravel()
    grads = np.empty((np.atleast_2d(X).shape[0], flat.size))
    for k in range(flat.size):
        shift = np.zeros_like(flat)
        shift[k] = np.pi / 2
        grads[:, k] = 0.5 * (expectation_z(X, flat + shift) - expectation_z(X, flat - shift))
    return grads


# --------------------------------------------------------------------------- #
# 2. De ⟨Z⟩ a una predicción y a un costo
# --------------------------------------------------------------------------- #


def expectation_to_proba(expz: np.ndarray) -> np.ndarray:
    """Convierte ⟨Z⟩ ∈ [−1, 1] en P(clase = 1) ∈ [0, 1].

    Decisión: medir |1⟩ ⇒ clase 1. Por la regla de Born (libro §2.3),
    P(1) = |⟨1|ψ⟩|² = (1 − ⟨Z⟩)/2. Así la probabilidad del modelo ES la
    probabilidad física de medir 1: en la QPU basta con contar unos.
    """
    return (1.0 - np.asarray(expz, dtype=float)) / 2.0


def binary_loss(proba: np.ndarray, y: np.ndarray) -> float:
    """Costo promedio entre las probabilidades predichas y las etiquetas y ∈ {0, 1}.

    Decisión: entropía cruzada binaria (la misma que usa una regresión logística),
        −mean(y·log p + (1−y)·log(1−p)),
    que castiga más los errores "seguros". Se recorta p a [ε, 1−ε] para evitar log(0).
    (Alternativa válida: MSE, mean((p − y)²), más suave pero menos exigente.)
    """
    eps = 1e-9
    p = np.clip(np.asarray(proba, dtype=float), eps, 1 - eps)
    y = np.asarray(y, dtype=float)
    return float(-np.mean(y * np.log(p) + (1 - y) * np.log(1 - p)))


# --------------------------------------------------------------------------- #
# 3. Entrenamiento (siempre en simulador, nunca en la QPU)
# --------------------------------------------------------------------------- #


@dataclass
class VQC:
    """Clasificador de 1 qubit con re-uploading ya entrenado (θ congelado)."""

    n_layers: int
    theta: np.ndarray
    history: list[float] = field(default_factory=list)

    def predict_proba(self, X: np.ndarray) -> np.ndarray:
        return expectation_to_proba(expectation_z(X, self.theta))

    def predict(self, X: np.ndarray) -> np.ndarray:
        return (self.predict_proba(X) >= 0.5).astype(int)

    def score(self, X: np.ndarray, y: np.ndarray) -> float:
        return float(np.mean(self.predict(X) == y))

    def save(self, path) -> None:
        np.savez(path, theta=self.theta, n_layers=self.n_layers, history=self.history)

    @classmethod
    def load(cls, path) -> "VQC":
        d = np.load(path)
        return cls(int(d["n_layers"]), d["theta"], list(d["history"]))


def train_vqc(
    X: np.ndarray, y: np.ndarray, n_layers: int, seed: int = 0, maxiter: int = 300
) -> VQC:
    """Entrena θ minimizando ``binary_loss`` con L-BFGS-B sobre el simulador NumPy."""
    rng = np.random.default_rng(seed)
    theta0 = rng.uniform(-np.pi, np.pi, n_params(n_layers))
    history: list[float] = []

    def objective(flat):
        value = binary_loss(expectation_to_proba(expectation_z(X, flat)), y)
        history.append(float(value))
        return value

    res = minimize(objective, theta0, method="L-BFGS-B", options={"maxiter": maxiter})
    return VQC(n_layers=n_layers, theta=res.x.reshape(-1, 3), history=history)


# --------------------------------------------------------------------------- #
# 4. Kernel cuántico (QSVC)
# --------------------------------------------------------------------------- #


def statevectors(feature_map: QuantumCircuit, X: np.ndarray) -> np.ndarray:
    """Estado |φ(x)⟩ = U_Φ(x)|0⟩ para cada x; devuelve (N, 2ⁿ)."""
    return np.array([Statevector.from_instruction(bind(feature_map, x)).data for x in np.atleast_2d(X)])


def kernel_matrix(feature_map: QuantumCircuit, XA: np.ndarray, XB: np.ndarray | None = None) -> np.ndarray:
    """K_ij = |⟨φ(a_i)|φ(b_j)⟩|². Se pasa a ``SVC(kernel="precomputed")``."""
    A = statevectors(feature_map, XA)
    B = A if XB is None else statevectors(feature_map, XB)
    return np.abs(A.conj() @ B.T) ** 2
