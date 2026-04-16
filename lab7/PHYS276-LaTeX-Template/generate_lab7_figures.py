from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt


OUTDIR = Path(__file__).resolve().parent / "figures"
OUTDIR.mkdir(exist_ok=True)


R_TOTAL = 50 + 50.2 + 216.2
R_R = 50.2
L_NEW = 99.9e-3
C_NEW = 9.55e-9
Q_NEW = 1 / R_TOTAL * np.sqrt(L_NEW / C_NEW)
F0_NEW = 1 / (2 * np.pi * np.sqrt(L_NEW * C_NEW))
V_DRIVE = 1.0

F_MEASURE = np.array(
    [2425, 3637, 3880, 4122, 4365, 4510, 4607, 4704, 4850, 4995, 5092, 5189, 5335, 5577, 5820, 7275, 8487, 9700],
    dtype=float,
)
V_R = np.array(
    [12.1e-3, 24.1e-3, 28.5e-3, 34.6e-3, 44e-3, 53e-3, 61e-3, 74e-3, 94e-3, 121e-3, 135e-3, 139e-3, 123e-3, 88e-3, 64e-3, 24e-3, 17.3e-3, 13.3e-3],
    dtype=float,
)
V_C = np.array(
    [1.4, 1.97, 2.25, 2.65, 3.4, 3.9, 4.3, 5.0, 6.4, 8.0, 8.8, 8.8, 7.8, 5.4, 3.8, 1.13, 620e-3, 420e-3],
    dtype=float,
)
V_L = np.array(
    [320e-3, 1.01, 1.29, 1.69, 2.4, 2.9, 3.4, 4.2, 5.6, 7.4, 8.4, 8.8, 8.0, 6.0, 4.6, 2.1, 1.65, 1.49],
    dtype=float,
)
DELTA_T_US = np.array(
    [89.16, 61.08, 56.40, 51.12, 47.04, 44.20, 41.40, 38.20, 31.80, 19.64, 9.06, -2.12, -16.70, -27.80, -31.08, -30.30, -27.80, -23.20],
    dtype=float,
)
PHI = 2 * np.pi * F_MEASURE * DELTA_T_US * 1e-6


Q_C, V0_C, F0_C = 8.532, 1.052, 5188.0
Q_L, V0_L, F0_L = 8.439, 1.046, 5177.0
Q_R, V0_R, F0_R = 8.430, 0.1396, 5177.0
Q_PHI, F0_PHI = 10.08, 5175.0


plt.rcParams.update(
    {
        "figure.dpi": 150,
        "savefig.dpi": 300,
        "font.size": 10,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.grid": True,
        "grid.alpha": 0.25,
        "legend.frameon": False,
    }
)


def Lambda(freq, q_value, v0, f0):
    return v0 / np.sqrt(1 + q_value**2 * ((freq / f0) - (f0 / freq)) ** 2)


def capacitor_voltage(freq, q_value, v0, f0):
    return q_value * Lambda(freq, q_value, v0, f0) * (f0 / freq)


def inductor_voltage(freq, q_value, v0, f0):
    return q_value * Lambda(freq, q_value, v0, f0) * (freq / f0)


def resistor_voltage(freq, q_value, v0, f0):
    return Lambda(freq, q_value, v0, f0)


def phase_shift(freq, f0, q_value):
    return np.arctan(q_value * (f0 / freq) - q_value * (freq / f0))


def save_circuit_diagram():
    fig, ax = plt.subplots(figsize=(8.2, 2.8))
    ax.set_xlim(0, 12)
    ax.set_ylim(-2.2, 2.2)
    ax.axis("off")

    # Baseline wires
    ax.plot([1.6, 3.0], [0, 0], color="black", lw=2)
    ax.plot([4.2, 5.0], [0, 0], color="black", lw=2)
    ax.plot([6.6, 7.3], [0, 0], color="black", lw=2)
    ax.plot([8.3, 10.4], [0, 0], color="black", lw=2)
    ax.plot([10.4, 10.4], [0, -1.4], color="black", lw=2)
    ax.plot([10.4, 1.6], [-1.4, -1.4], color="black", lw=2)
    ax.plot([1.6, 1.6], [-1.4, -0.4], color="black", lw=2)

    # AC source
    source = plt.Circle((1.6, -0.1), 0.45, fill=False, lw=2)
    ax.add_patch(source)
    theta = np.linspace(-np.pi / 2, 3 * np.pi / 2, 200)
    ax.plot(1.6 + 0.25 * theta / np.pi, -0.1 + 0.15 * np.sin(theta), color="black", lw=1.5)
    ax.text(0.5, 0.7, r"WaveGen $V_S$", fontsize=11)
    ax.text(1.3, -1.85, r"$R_S = 50\,\Omega$", fontsize=10)

    # Resistor zig-zag
    x_res = np.array([3.0, 3.2, 3.4, 3.6, 3.8, 4.0, 4.2])
    y_res = np.array([0.0, 0.35, -0.35, 0.35, -0.35, 0.35, 0.0])
    ax.plot(x_res, y_res, color="black", lw=2)
    ax.text(3.15, 0.8, r"$R_R = 50.2\,\Omega$", fontsize=10)
    ax.text(3.35, -0.85, r"$V_R$", fontsize=10, color="#1f77b4")

    # Inductor
    coils = np.linspace(5.0, 6.6, 5)
    for center in coils[:-1]:
        t = np.linspace(-np.pi, 0, 80)
        ax.plot(center + 0.4 * (t + np.pi) / np.pi, 0.35 * np.sin(t), color="black", lw=2)
    ax.text(5.25, 0.8, r"$L = 99.9\,\mathrm{mH}$", fontsize=10)
    ax.text(5.6, -0.85, r"$V_L$", fontsize=10, color="#ff7f0e")

    # Capacitor
    ax.plot([7.3, 7.3], [-0.6, 0.6], color="black", lw=2)
    ax.plot([8.0, 8.0], [-0.6, 0.6], color="black", lw=2)
    ax.plot([7.3, 7.3], [0, 0], marker="o", color="black", ms=3)
    ax.plot([8.0, 8.0], [0, 0], marker="o", color="black", ms=3)
    ax.text(7.1, 0.8, r"$C = 9.55\,\mathrm{nF}$", fontsize=10)
    ax.text(7.35, -0.85, r"$V_C$", fontsize=10, color="#2ca02c")

    # Inductor resistance note
    ax.text(9.0, 0.8, r"$R_L = 216.2\,\Omega$", fontsize=10)
    ax.text(8.7, -1.85, "Series LRC resonator", fontsize=10)

    fig.tight_layout()
    fig.savefig(OUTDIR / "circuit.png", bbox_inches="tight")
    plt.close(fig)


def save_voltage_data():
    fig, ax = plt.subplots(figsize=(6.4, 4.2))
    ax.plot(F_MEASURE, V_R, "o-", ms=4, lw=1.5, label=r"$V_R$ measured")
    ax.plot(F_MEASURE, V_C, "s-", ms=4, lw=1.5, label=r"$V_C$ measured")
    ax.plot(F_MEASURE, V_L, "^-", ms=4, lw=1.5, label=r"$V_L$ measured")
    ax.set_xlabel("Frequency (Hz)")
    ax.set_ylabel("Peak-to-peak voltage (V)")
    ax.set_title("Measured Component Voltages vs Frequency")
    ax.legend(ncol=1)
    fig.tight_layout()
    fig.savefig(OUTDIR / "voltage_data.png", bbox_inches="tight")
    plt.close(fig)


def save_component_fits():
    f_plot = np.linspace(F_MEASURE.min(), F_MEASURE.max(), 1200)
    fig, axes = plt.subplots(3, 1, figsize=(6.4, 8.4), sharex=True)

    panels = [
        (axes[0], V_C, capacitor_voltage(f_plot, Q_C, V0_C, F0_C), r"$V_C$ data", "Capacitor fit", Q_C, F0_C, "#2ca02c"),
        (axes[1], V_L, inductor_voltage(f_plot, Q_L, V0_L, F0_L), r"$V_L$ data", "Inductor fit", Q_L, F0_L, "#ff7f0e"),
        (axes[2], V_R, resistor_voltage(f_plot, Q_R, V0_R, F0_R), r"$V_R$ data", "Resistor fit", Q_R, F0_R, "#1f77b4"),
    ]

    for ax, data, fit, data_label, title, q_value, f0_value, color in panels:
        ax.plot(F_MEASURE, data, "o", ms=4, color=color, label=data_label)
        ax.plot(f_plot, fit, "-", lw=2, color="black", label="Best-fit curve")
        ax.set_ylabel("Voltage (V)")
        ax.set_title(f"{title}: Q = {q_value:.2f}, f0 = {f0_value:.0f} Hz")
        ax.legend(loc="best")

    axes[-1].set_xlabel("Frequency (Hz)")
    fig.tight_layout()
    fig.savefig(OUTDIR / "component_fits.png", bbox_inches="tight")
    plt.close(fig)


def save_phase_fit():
    f_plot = np.linspace(F_MEASURE.min(), F_MEASURE.max(), 1200)
    fig, ax = plt.subplots(figsize=(6.4, 4.2))
    ax.plot(F_MEASURE, PHI, "o", ms=4, color="#9467bd", label="Measured phase")
    ax.plot(f_plot, phase_shift(f_plot, F0_PHI, Q_PHI), "-", lw=2, color="black", label="Best-fit curve")
    ax.axhline(0, color="0.4", lw=1, ls="--")
    ax.set_xlabel("Frequency (Hz)")
    ax.set_ylabel("Phase (rad)")
    ax.set_title(rf"Phase Fit: $Q = {Q_PHI:.2f}$, $f_0 = {F0_PHI:.0f}\,\mathrm{{Hz}}$")
    ax.legend()
    fig.tight_layout()
    fig.savefig(OUTDIR / "phase_fit.png", bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    save_circuit_diagram()
    save_voltage_data()
    save_component_fits()
    save_phase_fit()
