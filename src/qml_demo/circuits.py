"""Circuitos cuánticos del proyecto.

Dos familias, ambas con Qiskit:

1. ``reuploading_circuit``: clasificador de 1 qubit con *data re-uploading*
   (Pérez-Salinas et al., 2020). Es el modelo VQC de la demo.
2. ``kernel_feature_map``: mapa de características para el kernel cuántico
   (QSVC), en el estilo de Havlíček et al. (2019).

Convención de parámetros del re-uploading (1 qubit, datos 2D, L capas):

    W(θ_0) · [S(x) · W(θ_1)] · … · [S(x) · W(θ_L)]

    S(x)   = Ry(x_0) seguido de Rz(x_1)       (codificación del dato)
    W(θ_l) = Rz(θ_l0) · Ry(θ_l1) · Rz(θ_l2)   (rotación general de 1 qubit, libro §5.4.1)

En total hay 3·(L+1) parámetros entrenables, guardados como una matriz θ de
forma (L+1, 3).
"""

from __future__ import annotations

from qiskit import QuantumCircuit
from qiskit.circuit import ParameterVector

N_FEATURES = 2


def n_params(n_layers: int) -> int:
    """Número de parámetros entrenables del clasificador de 1 qubit."""
    return 3 * (n_layers + 1)


def reuploading_circuit(n_layers: int) -> QuantumCircuit:
    """Construye el clasificador de 1 qubit con ``n_layers`` re-uploads.

    El circuito queda **sin medir** y con parámetros libres:
    ``x[0], x[1]`` (dato) y ``θ[0..3(L+1)-1]`` (pesos).
    """
    if n_layers < 1:
        raise ValueError("n_layers debe ser >= 1")

    x = ParameterVector("x", N_FEATURES)
    theta = ParameterVector("θ", n_params(n_layers))
    qc = QuantumCircuit(1, name=f"reupload_L{n_layers}")

    def trainable_block(layer: int) -> None:
        k = 3 * layer
        qc.rz(theta[k], 0)
        qc.ry(theta[k + 1], 0)
        qc.rz(theta[k + 2], 0)

    trainable_block(0)
    for layer in range(1, n_layers + 1):
        qc.barrier()
        qc.ry(x[0], 0)  # S(x): el dato entra como ángulos de rotación
        qc.rz(x[1], 0)
        trainable_block(layer)
    return qc


def kernel_feature_map(reps: int = 2) -> QuantumCircuit:
    """Feature map de 2 qubits para el kernel cuántico.

    Cada repetición: H en ambos qubits, Rz(x_i) en cada qubit y una
    interacción Rzz(x_0·x_1) que **entrelaza** los qubits (libro §3.2).
    """
    x = ParameterVector("x", N_FEATURES)
    qc = QuantumCircuit(2, name=f"feature_map_r{reps}")
    for _ in range(reps):
        qc.h([0, 1])
        qc.rz(x[0], 0)
        qc.rz(x[1], 1)
        qc.rzz(x[0] * x[1], 0, 1)
    return qc


def bind(circuit: QuantumCircuit, x, theta=None) -> QuantumCircuit:
    """Asigna valores numéricos a ``x`` (y a ``θ``, si el circuito los tiene)."""
    values: dict = {}
    for p in circuit.parameters:
        vec, idx = p.vector.name, p.index
        if vec == "x":
            values[p] = float(x[idx])
        elif vec == "θ":
            if theta is None:
                raise ValueError("El circuito tiene parámetros θ pero no se entregaron")
            values[p] = float(theta.ravel()[idx])
    return circuit.assign_parameters(values)
