"""Tests de sanidad: comprueban predicciones derivadas a mano (la "Etapa 1: teoría")."""

import numpy as np
import pytest

from qml_demo.circuits import kernel_feature_map, n_params, reuploading_circuit
from qml_demo.models import (
    expectation_z,
    expectation_z_qiskit,
    kernel_matrix,
    parameter_shift_grad,
)

rng = np.random.default_rng(7)


def test_param_count():
    for L in (1, 3, 5):
        qc = reuploading_circuit(L)
        assert n_params(L) == 3 * (L + 1)
        assert qc.num_parameters == n_params(L) + 2  # + x0, x1


def test_expectation_matches_analytic_cos():
    """Con θ = 0 y L = 1 el circuito es Ry(x0)·Rz(x1)|0⟩, así que ⟨Z⟩ = cos(x0)."""
    X = rng.uniform(-np.pi, np.pi, (20, 2))
    theta = np.zeros((2, 3))
    np.testing.assert_allclose(expectation_z(X, theta), np.cos(X[:, 0]), atol=1e-12)


@pytest.mark.parametrize("L", [1, 3])
def test_numpy_simulator_matches_qiskit(L):
    """El simulador rápido de NumPy y el Statevector de Qiskit deben coincidir."""
    X = rng.uniform(-np.pi, np.pi, (8, 2))
    theta = rng.uniform(-np.pi, np.pi, (L + 1, 3))
    np.testing.assert_allclose(expectation_z(X, theta), expectation_z_qiskit(X, theta), atol=1e-10)


def test_parameter_shift_equals_finite_differences():
    X = rng.uniform(-np.pi, np.pi, (5, 2))
    theta = rng.uniform(-np.pi, np.pi, 6)
    ps = parameter_shift_grad(X, theta)
    eps = 1e-6
    for k in range(theta.size):
        d = np.zeros_like(theta)
        d[k] = eps
        fd = (expectation_z(X, theta + d) - expectation_z(X, theta - d)) / (2 * eps)
        np.testing.assert_allclose(ps[:, k], fd, atol=1e-6)


def test_fourier_degree_bounded_by_L():
    """La salida con L re-uploads en x0 (x1 = 0) no tiene frecuencias mayores que L."""
    L = 3
    theta = rng.uniform(-np.pi, np.pi, (L + 1, 3))
    x0 = np.linspace(-np.pi, np.pi, 64, endpoint=False)
    f = expectation_z(np.c_[x0, np.zeros_like(x0)], theta)
    spectrum = np.abs(np.fft.rfft(f)) / len(f)
    assert np.all(spectrum[L + 1:] < 1e-10)
    assert spectrum[1 : L + 1].max() > 1e-3


def test_kernel_properties():
    X = rng.uniform(-np.pi, np.pi, (6, 2))
    K = kernel_matrix(kernel_feature_map(), X)
    np.testing.assert_allclose(np.diag(K), 1.0, atol=1e-10)  # |⟨φ(x)|φ(x)⟩|² = 1
    np.testing.assert_allclose(K, K.T, atol=1e-12)  # simétrica
    assert np.all(np.linalg.eigvalsh(K) > -1e-10)  # semidefinida positiva


def test_proba_and_loss():
    from qml_demo.models import binary_loss, expectation_to_proba

    # ⟨Z⟩ = 1 ⇒ |0⟩ seguro ⇒ P(1) = 0;  ⟨Z⟩ = −1 ⇒ P(1) = 1;  ⟨Z⟩ = 0 ⇒ 1/2
    np.testing.assert_allclose(expectation_to_proba(np.array([1.0, -1.0, 0.0])), [0.0, 1.0, 0.5])
    assert binary_loss(np.array([0.0, 1.0]), np.array([0, 1])) < 1e-6
    assert binary_loss(np.array([0.5, 0.5]), np.array([0, 1])) == pytest.approx(np.log(2))


def test_training_learns_moons():
    from qml_demo.data import load_dataset
    from qml_demo.models import train_vqc

    ds = load_dataset("moons")
    assert train_vqc(ds.X_train, ds.y_train, n_layers=3, seed=0).score(ds.X_test, ds.y_test) > 0.9
