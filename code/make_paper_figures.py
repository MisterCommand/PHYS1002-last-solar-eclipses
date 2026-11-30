"""Generate publication figures for the PSJ research paper that complement existing M5/M6/H3 figures.

Writes:
  results/paper_fig1_published_reproductions.png
  results/paper_fig2_probability_physical.png
"""
from dataclasses import replace
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

import eclipse_model as m
from run_m3 import INK, INK2, MUTED, GRID, AXIS, SURFACE, SERIES, style

RESULTS = Path(__file__).resolve().parent.parent / "results"


def fig_reproductions(path: Path) -> None:
    """Published estimates vs reproduced values, plus our M6 5-95% intervals for T1 and T2."""
    # (label, category, reported, reproduced)
    items = [
        ("Odenwald (2024): polynomial fits", "T0", 246.0, m.end_time_myr(m.published("odenwald").setup)),
        ("Gonzalez (1999): 'perfect' uninterrupted (>=30\")", "T1", 250.0,
         m.end_time_myr(m.gonzalez_setup(m.GONZALEZ_PERFECT_EXCESS_ARCSEC))),
        ("Gonzalez (1999): total uninterrupted", "T1", 300.0, m.end_time_myr(m.gonzalez_setup(0.0))),
        ("Popinchalk (2024): mean perigee & 1 au", "T0", 380.0, m.end_time_myr(m.published("popinchalk").setup)),
        ("Fienberg (2006): geocentric, fixed Sun", "T0", 600.0, m.end_time_myr(m.published("fienberg").setup)),
        ("Meeus (2002): totality becomes intermittent", "T1", 620.0, m.end_time_myr(m.published("meeus_t1").setup)),
        ("Holmes (undated): 1.3 cm/yr + solar + de/dt*", "T2", 1170.0, m.end_time_myr(m.published("holmes").setup)),
        ("Meeus (2002): last total eclipse (fixed Sun)", "T2", 1210.0, m.end_time_myr(m.published("meeus_t2").setup)),
    ]

    fig, ax = plt.subplots(figsize=(10.2, 5.0), facecolor=SURFACE)
    style(ax)
    ax.grid(True, axis="x", color=GRID, linewidth=0.6)
    ax.grid(False, axis="y")

    # Shaded M6 5-95% intervals (D2 weights)
    ax.axvspan(730, 1101, color=SERIES[0], alpha=0.13, linewidth=0)
    ax.axvline(840, color=SERIES[0], linewidth=1.3, linestyle=(0, (4, 2)), zorder=2)
    ax.text(915, len(items) + 0.05, "This work T1: 840 Myr\n(5–95%: 730–1,101)",
            color=SERIES[0], fontsize=8, ha="center", va="bottom", fontweight="bold",
            bbox=dict(facecolor=SURFACE, edgecolor="none", alpha=0.85, pad=1.5))

    ax.axvspan(1477, 2083, color=SERIES[1], alpha=0.13, linewidth=0)
    ax.axvline(1664, color=SERIES[1], linewidth=1.3, linestyle=(0, (4, 2)), zorder=2)
    ax.text(1780, len(items) + 0.05, "This work T2: 1,664 Myr\n(5–95%: 1,477–2,083)",
            color=SERIES[1], fontsize=8, ha="center", va="bottom", fontweight="bold",
            bbox=dict(facecolor=SURFACE, edgecolor="none", alpha=0.85, pad=1.5))

    ys = np.arange(len(items))[::-1]
    for y, (label, cat, rep_val, mod_val) in zip(ys, items):
        ax.plot([rep_val, mod_val], [y, y], color=AXIS, linewidth=1.5, zorder=3)
        ax.plot(rep_val, y, "o", color=INK, markersize=6, zorder=4,
                label="Reported in source" if y == ys[0] else None)
        ax.plot(mod_val, y, "D", color=SERIES[2], markersize=5.5, markeredgecolor=SURFACE,
                markeredgewidth=0.8, zorder=5,
                label="Reproduced from stated inputs" if y == ys[0] else None)
        hi = max(rep_val, mod_val)
        diff_pct = (mod_val - rep_val) / rep_val * 100.0
        ax.text(hi + 26, y, f"{rep_val:,.0f} vs {mod_val:,.0f} ({diff_pct:+.1f}%)",
                color=INK2, fontsize=8, va="center",
                bbox=dict(facecolor=SURFACE, edgecolor="none", alpha=0.7, pad=0.8))

    # Also show M1 partial Holmes without de/dt as open marker on the Holmes row
    y_holmes = ys[6]
    h_full = m.end_time_myr(m.published("holmes").setup)
    h_partial = m.holmes_variants()["no eccentricity rise"]
    ax.plot(h_partial, y_holmes, "s", color=MUTED, markersize=5, markerfacecolor=SURFACE, zorder=4,
            label=f"Holmes without lunar de/dt ({h_partial:,.0f} Myr)")
    ax.plot([h_partial, h_full], [y_holmes, y_holmes], color=MUTED, linewidth=1.0, linestyle=":", zorder=2)

    ax.set_yticks(ys)
    ax.set_yticklabels([it[0] for it in items], fontsize=8.5, color=INK)
    ax.set_xlim(120, 2240)
    ax.set_ylim(-0.7, len(items) + 0.85)
    ax.set_xlabel("Time from present (Myr)", color=INK2, fontsize=9)
    ax.set_title("Published eclipse-extinction estimates reproduced from stated inputs vs. physical constraints",
                 color=INK, fontsize=9.6, loc="left", pad=10)
    ax.legend(frameon=True, facecolor=SURFACE, edgecolor=GRID, fontsize=7.8,
              loc="lower left", ncol=1, labelcolor=INK)
    fig.tight_layout()
    fig.savefig(path, dpi=300, facecolor=SURFACE)
    plt.close(fig)


def fig_physical_probability(path: Path) -> None:
    """Two-panel figure: (a) apparent diameters over time; (b) P(totality possible) for S1-S4 (E2)."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.0, 4.3), facecolor=SURFACE)
    style(ax1)
    style(ax2)

    t = np.linspace(0.0, 2.5, 501)
    # Sun angular diameter band: e_earth = 0 (upper edge, largest aphelion Sun) to e_earth = 0.066 (1% tail, smallest Sun)
    s_sun0 = m.Setup("s0", earth_e=0.0, sun_growth=m.sun_bahcall2001)
    s_sun66 = m.Setup("s66", earth_e=0.066, sun_growth=m.sun_bahcall2001)
    d_sun_0 = 2.0 * m.sun_angle(t, s_sun0) / m.ARCSEC / 60.0
    d_sun_66 = 2.0 * m.sun_angle(t, s_sun66) / m.ARCSEC / 60.0
    ax1.fill_between(t, d_sun_66, d_sun_0, color="#eda100", alpha=0.22, linewidth=0,
                     label="Aphelion Sun band ($e_\\oplus = 0$ to $0.066$)")
    ax1.plot(t, d_sun_0, color="#c98500", linewidth=1.1, linestyle="--")
    ax1.plot(t, d_sun_66, color="#c98500", linewidth=1.1, linestyle=":")
    ax1.text(1.22, d_sun_0[244] + 0.14, "Sun ($e_\\oplus = 0$)", color="#9a6500", fontsize=7.8, rotation=24)
    ax1.text(2.47, 33.38, "Sun ($e_\\oplus = 0.066$, 1% tail)", color="#9a6500", fontsize=7.8, ha="right")

    scen_specs = [
        ("S1", "S1: modern dissipation ($f=1$)", SERIES[0]),
        ("S2-amasia", "S2: Amasia supercontinent", SERIES[1]),
        ("S4", "S4: rock-record central ($f=0.60$)", "#7a52cc"),
        ("S3", "S3: Tyler (2021) resonance", SERIES[2]),
    ]

    for key, label, col in scen_specs:
        s = m.with_history(m.with_orbit_shape(m.Setup(key), "E2"), key)
        d_moon = 2.0 * m.moon_angle(t, s) / m.ARCSEC / 60.0
        ls = "--" if key == "S2-amasia" else "-"
        ax1.plot(t, d_moon, color=col, linewidth=1.9, linestyle=ls, label=f"Moon ({label.split(':')[0]})")

        p = 100.0 * m.p_total_possible(t, s)
        ax2.plot(t, p, color=col, linewidth=1.9, linestyle=ls, label=label)

    ax1.set_xlim(0, 2.5)
    ax1.set_ylim(29.8, 34.4)
    ax1.set_xlabel("Time from present (Gyr)", color=INK2, fontsize=9)
    ax1.set_ylabel("Apparent angular diameter (arcmin)", color=INK2, fontsize=9)
    ax1.set_title("(a) Closest aphelion Moon vs. expanding Sun (E2)", color=INK, fontsize=9.8, loc="left")
    ax1.legend(frameon=True, facecolor=SURFACE, edgecolor=GRID, fontsize=7.5, loc="lower left", labelcolor=INK)

    for lvl, txt in ((99, "99% ($T_1$)"), (1, "1% ($T_2$)")):
        ax2.axhline(lvl, color=MUTED, linewidth=0.9, linestyle=(0, (3, 3)))
        ax2.text(2.48, lvl + (2.2 if lvl == 1 else -4.5), txt, color=INK2, fontsize=7.8, ha="right")

    # Add H2 limit curve
    t_h2 = np.linspace(0.0, m.BP01_T_MAX_GYR, 600)
    s_h2 = m.Setup("h2", recession_cm_yr=0.0, sun_growth=m.sun_bahcall2001)
    ax2.plot(t_h2, 100.0 * m.p_total_possible(t_h2, s_h2), color=MUTED, linewidth=1.5,
             linestyle=(0, (5, 2)), label="H2 limit: zero recession")

    ax2.set_xlim(0, 3.35)
    ax2.set_ylim(-2, 104)
    ax2.set_xlabel("Time from present (Gyr)", color=INK2, fontsize=9)
    ax2.set_ylabel("Fraction of time totality is possible (%)", color=INK2, fontsize=9)
    ax2.set_title("(b) Probability of totality across physical histories", color=INK, fontsize=9.8, loc="left")
    ax2.legend(frameon=False, fontsize=7.6, loc="upper right", bbox_to_anchor=(1.0, 0.93), labelcolor=INK)

    fig.tight_layout()
    fig.savefig(path, dpi=300, facecolor=SURFACE)
    plt.close(fig)


if __name__ == "__main__":
    RESULTS.mkdir(exist_ok=True)
    fig_reproductions(RESULTS / "paper_fig1_published_reproductions.png")
    fig_physical_probability(RESULTS / "paper_fig2_probability_physical.png")
    print("Generated paper figures successfully.")
