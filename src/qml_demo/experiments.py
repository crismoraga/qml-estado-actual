"""Experimentos del proyecto, reutilizados por ``scripts/reproducir.py`` y los notebooks.

Cada función hace un experimento, guarda su figura en ``results/figures`` y devuelve
los números para el informe. Todo es determinista (semillas fijas).
"""

from __future__ import annotations

import json
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from sklearn.svm import SVC

from .barren import scan as barren_scan
from .circuits import kernel_feature_map
from .classical import baselines, fit_and_score
from .data import Dataset, load_dataset
from .models import VQC, expectation_to_proba, expectation_z, kernel_matrix, train_vqc
from .plotting import CMAP, INK, ORANGE, SEQ, comparison_grid, make_grid, plot_decision_boundary

ROOT = Path(__file__).resolve().parents[2]
FIG = ROOT / "results" / "figures"
WEIGHTS = ROOT / "results" / "weights"
JOBS = ROOT / "results" / "qpu_jobs"
LAYERS = (1, 3, 5)
KERNEL_REPS = 2
KERNEL_SCALE = 0.25  # "bandwidth": escalar los ángulos evita que el kernel se concentre


def _save(fig, name: str) -> Path:
    FIG.mkdir(parents=True, exist_ok=True)
    path = FIG / name
    fig.savefig(path, dpi=150, bbox_inches="tight")
    return path


# --------------------------------------------------------------------------- #
# Acto 1 — intuición: serie de Fourier
# --------------------------------------------------------------------------- #


def fourier_intuition(seed: int = 3) -> dict:
    rng = np.random.default_rng(seed)
    x0 = np.linspace(-np.pi, np.pi, 400)
    xs = np.linspace(-np.pi, np.pi, 64, endpoint=False)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12, 3.8))
    max_freq = {}
    for i, L in enumerate(LAYERS):
        theta = rng.uniform(-np.pi, np.pi, (L + 1, 3))
        a1.plot(x0, expectation_z(np.c_[x0, np.zeros_like(x0)], theta), label=f"L = {L}")
        spec = np.abs(np.fft.rfft(expectation_z(np.c_[xs, np.zeros_like(xs)], theta))) / len(xs)
        a2.bar(np.arange(8) + 0.27 * (i - 1), spec[:8], width=0.27, label=f"L = {L}")
        max_freq[L] = int(np.max(np.nonzero(spec > 1e-8)[0]))
    a1.set(xlabel="dato x₀", ylabel="⟨Z⟩", title="Más re-uploads ⇒ curvas más ricas")
    a2.set(xlabel="frecuencia ω", ylabel="|c_ω|", title="Espectro: nunca hay frecuencias > L")
    a1.legend(), a2.legend()
    _save(fig, "acto1_fourier.png")
    plt.close(fig)
    return {"max_frequency_by_L": max_freq}


def circuit_figure(n_layers: int = 2) -> Path:
    """Dibujo del circuito de re-uploading para las slides."""
    from .circuits import reuploading_circuit

    fig = reuploading_circuit(n_layers).draw(
        "mpl", fold=-1, style={"backgroundcolor": "#FDFCF9", "textcolor": INK, "gatetextcolor": "#FDFCF9",
                               "displaycolor": {"ry": ["#0E7C8A", "#FDFCF9"], "rz": ["#1F3B73", "#FDFCF9"]},
                               "barrierfacecolor": "#E07A1F"})
    path = _save(fig, f"circuito_reupload_L{n_layers}.png")
    plt.close(fig)
    return path


# --------------------------------------------------------------------------- #
# Acto 2 — clásico vs cuántico
# --------------------------------------------------------------------------- #


def train_all_vqcs(ds: Dataset) -> dict[int, VQC]:
    WEIGHTS.mkdir(parents=True, exist_ok=True)
    models = {}
    for L in LAYERS:
        m = train_vqc(ds.X_train, ds.y_train, n_layers=L, seed=0)
        m.save(WEIGHTS / f"vqc_{ds.name}_L{L}.npz")
        models[L] = m
    return models


def qsvc(ds: Dataset, reps: int = KERNEL_REPS, scale: float = KERNEL_SCALE):
    fm = kernel_feature_map(reps)
    Xtr = ds.X_train * scale
    model = SVC(kernel="precomputed").fit(kernel_matrix(fm, Xtr), ds.y_train)

    def predict(P):
        return model.predict(kernel_matrix(fm, P * scale, Xtr))

    acc = float(np.mean(predict(ds.X_test) == ds.y_test))
    return predict, acc


def classical_vs_quantum(name: str = "moons") -> dict:
    ds = load_dataset(name)
    classic = baselines()
    scores = fit_and_score(classic, ds.X_train, ds.y_train, ds.X_test, ds.y_test)
    vqcs = train_all_vqcs(ds)
    for L, m in vqcs.items():
        scores[f"VQC 1 qubit, L={L}"] = m.score(ds.X_test, ds.y_test)
    qsvc_predict, scores["QSVC (kernel cuántico)"] = qsvc(ds)

    panels = [(f"{n}\nacc = {scores[n]:.2f}", m.predict) for n, m in classic.items()]
    panels += [(f"VQC 1 qubit, L={L}\nacc = {scores[f'VQC 1 qubit, L={L}']:.2f}", m.predict_proba) for L, m in vqcs.items()]
    panels.append((f"QSVC (kernel cuántico)\nacc = {scores['QSVC (kernel cuántico)']:.2f}", qsvc_predict))
    fig = comparison_grid(panels, ds.X_test, ds.y_test, ncols=4, grid=50)
    fig.suptitle(f"Dataset '{name}' — fronteras de decisión (puntos = test)", y=1.02)
    _save(fig, f"acto2_fronteras_{name}.png")
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(6, 3.5))
    for L, m in vqcs.items():
        ax.plot(m.history, label=f"L = {L}")
    ax.set(xlabel="evaluaciones del costo", ylabel="entropía cruzada", yscale="log", title=f"Entrenamiento VQC ({name})")
    ax.legend()
    _save(fig, f"acto2_entrenamiento_{name}.png")
    plt.close(fig)

    n_params = {f"VQC 1 qubit, L={L}": int(m.theta.size) for L, m in vqcs.items()}
    n_params["MLP (16-16)"] = int(sum(w.size for w in classic["MLP (16-16)"].coefs_) + sum(b.size for b in classic["MLP (16-16)"].intercepts_))
    return {"dataset": name, "accuracy_test": scores, "n_params": n_params}


# --------------------------------------------------------------------------- #
# Kernel: efecto de reps y del escalado (concentración)
# --------------------------------------------------------------------------- #


def kernel_study(name: str = "moons") -> dict:
    ds = load_dataset(name)
    rows = []
    for reps in (1, 2, 3):
        for scale in (0.25, 0.5, 1.0):
            fm = kernel_feature_map(reps)
            K = kernel_matrix(fm, ds.X_train * scale)
            _, acc = qsvc(ds, reps, scale)
            off = float(K[~np.eye(len(K), dtype=bool)].mean())
            rows.append({"reps": reps, "scale": scale, "accuracy": acc, "mean_offdiag": off})
    fig, axes = plt.subplots(1, 3, figsize=(12, 3.8))
    for ax, scale in zip(axes, (0.25, 0.5, 1.0)):
        K = kernel_matrix(kernel_feature_map(KERNEL_REPS), ds.X_train[:60] * scale)
        im = ax.imshow(K, cmap=SEQ, vmin=0, vmax=1)
        ax.set_title(f"escala = {scale}")
        ax.set_xticks([]), ax.set_yticks([])
    fig.colorbar(im, ax=axes, shrink=0.8)
    fig.suptitle("Matriz de kernel cuántico: ángulos más grandes ⇒ kernel más 'concentrado'")
    _save(fig, "kernel_matrices.png")
    plt.close(fig)
    return {"grid": rows}


# --------------------------------------------------------------------------- #
# Ruido de muestreo (shots) y Acto 3 — fake backend
# --------------------------------------------------------------------------- #


def shots_study(name: str = "moons", L: int = 5, seed: int = 0) -> dict:
    """Simula la medición finita: con N shots, P(1) se estima como (#unos)/N."""
    ds = load_dataset(name)
    model = VQC.load(WEIGHTS / f"vqc_{name}_L{L}.npz")
    p = model.predict_proba(ds.X_test)
    rng = np.random.default_rng(seed)
    shots_list = [1, 4, 16, 64, 256, 1024, 4096]
    accs = []
    for N in shots_list:
        trials = [np.mean(((rng.binomial(N, p) / N) >= 0.5) == ds.y_test) for _ in range(50)]
        accs.append(float(np.mean(trials)))
    fig, ax = plt.subplots(figsize=(6, 3.5))
    ax.semilogx(shots_list, accs, "o-", base=2)
    ax.axhline(model.score(ds.X_test, ds.y_test), ls="--", c=ORANGE, label="ideal (∞ shots)")
    ax.set(xlabel="shots por punto", ylabel="accuracy (test)", title="Error de muestreo: la QPU solo entrega estimaciones")
    ax.legend()
    _save(fig, "shots_accuracy.png")
    plt.close(fig)
    return dict(zip(map(str, shots_list), accs))


def noise_study(name: str = "moons", L: int = 5, shots: int = 1024) -> dict:
    from .ibm import fake_backend, run_expectations

    ds = load_dataset(name)
    model = VQC.load(WEIGHTS / f"vqc_{name}_L{L}.npz")
    backend = fake_backend()
    exp_noisy, _ = run_expectations(ds.X_test, model.theta, backend, shots=shots)
    acc_noisy = float(np.mean((expectation_to_proba(exp_noisy) >= 0.5) == ds.y_test))
    exp_ideal = expectation_z(ds.X_test, model.theta)
    fig, ax = plt.subplots(figsize=(4.5, 4.5))
    ax.scatter(exp_ideal, exp_noisy, c=ds.y_test, cmap=CMAP, edgecolors=INK, linewidths=0.6, s=24)
    ax.plot([-1, 1], [-1, 1], "--", color=INK, lw=1)
    ax.set(xlabel="⟨Z⟩ ideal", ylabel=f"⟨Z⟩ con ruido ({backend.name})", title="Acto 3: ideal vs ruido realista")
    _save(fig, "acto3_ruido.png")
    plt.close(fig)
    return {
        "backend": backend.name,
        "shots": shots,
        "accuracy_ideal": model.score(ds.X_test, ds.y_test),
        "accuracy_noisy": acc_noisy,
        "mean_abs_error_expz": float(np.mean(np.abs(exp_noisy - exp_ideal))),
    }


# --------------------------------------------------------------------------- #
# Acto 4 — mapa de decisión en un backend IBM (fake o real)
# --------------------------------------------------------------------------- #


def decision_map_on_backend(backend, name: str = "moons", L: int = 5, grid: int = 10, shots: int = 1024, tag: str = "fake") -> dict:
    """Evalúa el modelo congelado en una grilla grid×grid en ``backend`` y guarda job + figura.

    Con un backend REAL consume minutos de QPU (grid=10 → 100 circuitos de 1 qubit).
    """
    from .ibm import run_expectations, save_job

    ds = load_dataset(name)
    model = VQC.load(WEIGHTS / f"vqc_{name}_L{L}.npz")
    xx, yy, pts = make_grid(grid)
    exp_hw, job = run_expectations(pts, model.theta, backend, shots=shots)
    p_hw = expectation_to_proba(exp_hw)
    path = save_job(f"acto4_grilla_{grid}x{grid}_{tag}", pts, exp_hw, model.theta, backend, job, {"shots": shots, "dataset": name, "n_layers": L})
    plot_qpu_vs_sim(path)
    return {"job_file": path.relative_to(ROOT).as_posix(), "backend": getattr(backend, "name", str(backend)),
            "agreement_with_ideal": float(np.mean((p_hw >= 0.5) == (model.predict_proba(pts) >= 0.5)))}


def plot_qpu_vs_sim(job_path) -> Path:
    """Figura del Acto 4 a partir de un job guardado (sirve como respaldo en vivo)."""
    data = json.loads(Path(job_path).read_text(encoding="utf-8"))
    pts = np.array(data["X"])
    grid = int(round(np.sqrt(len(pts))))
    theta = np.array(data["theta"])
    ds = load_dataset(data.get("dataset", "moons"))
    p_hw = expectation_to_proba(np.array(data["expectation_z"])).reshape(grid, grid)
    xx, yy = pts[:, 0].reshape(grid, grid), pts[:, 1].reshape(grid, grid)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(9, 4.2))
    model = VQC(n_layers=theta.shape[0] - 1, theta=theta)
    plot_decision_boundary(a1, model.predict_proba, ds.X_test, ds.y_test, "Simulador ideal", grid=60)
    a2.contourf(xx, yy, p_hw, levels=20, cmap=CMAP, alpha=0.6, vmin=0, vmax=1)
    a2.contour(xx, yy, p_hw, levels=[0.5], colors=INK, linewidths=1.4)
    a2.scatter(ds.X_test[:, 0], ds.X_test[:, 1], c=ds.y_test, cmap=CMAP, edgecolors=INK, linewidths=0.6, s=22)
    a2.set_xticks([]), a2.set_yticks([])
    a2.set_title(f"Medido en {data['backend']} ({grid}×{grid} puntos, {data.get('shots', '?')} shots)", fontsize=10)
    out = _save(fig, f"{Path(job_path).stem}.png")
    plt.close(fig)
    return out


# --------------------------------------------------------------------------- #
# Extra — barren plateau
# --------------------------------------------------------------------------- #


def barren_plateau(n_samples: int = 200, max_qubits: int = 8) -> dict:
    res = barren_scan(qubits=range(2, max_qubits + 1),
                      configs=(("global", "deep"), ("global", "shallow"), ("local", "shallow")),
                      n_samples=n_samples)
    fig, ax = plt.subplots(figsize=(6.5, 4))
    for label, v in res["variances"].items():
        ax.semilogy(res["n"], v, "o-", label=label)
    ax.set(xlabel="número de qubits n", ylabel="Var[∂C/∂θ₀]", title="Barren plateau: el gradiente desaparece al crecer n")
    ax.legend(fontsize=8)
    _save(fig, "barren_plateau.png")
    plt.close(fig)
    slopes = {k: float(np.polyfit(res["n"], np.log10(v), 1)[0]) for k, v in res["variances"].items()}
    res["log10_slope_per_qubit"] = slopes
    return res
