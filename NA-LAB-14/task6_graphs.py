"""Task 6 - Graphical comparison. Saves two figures in screenshots/."""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from cooling import H, K, ORDERS, T0, T_END, TA, exact, solve

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "screenshots")
os.makedirs(OUT, exist_ok=True)
STYLE = {1: ("#257de0", "o"), 2: ("#f47230", "s"), 4: ("#00b894", "^")}
plt.rcParams.update({"font.size": 11, "axes.spines.top": False,
                     "axes.spines.right": False, "axes.grid": True,
                     "grid.color": "#e6e6e6", "axes.axisbelow": True})

# Figure 1: temperature against time
fig, ax = plt.subplots(figsize=(8, 4.8))
fine = [T_END * i / 300 for i in range(301)]
ax.plot(fine, [exact(t) for t in fine], color="#191919", lw=2, label="Analytical")
for p in ORDERS:
    color, marker = STYLE[p]
    # Order 4 is drawn hollow and larger so that order 2 stays visible inside it
    hollow = p == 4
    ax.plot(*solve(p), ls="--" if p == 1 else "none", lw=1.5, color=color,
            marker=marker, ms=11 if hollow else 6,
            mfc="none" if hollow else color, mew=1.8 if hollow else 1,
            label=f"Taylor order {p}" + (" (Euler)" if p == 1 else ""))
ax.axhline(TA, color="#666666", lw=1, ls=":")
ax.text(0, TA + 1, f"Ambient temperature = {TA:g} °C", color="#666666", fontsize=10)
ax.set(xlabel="Time (min)", ylabel="Temperature (°C)", ylim=(20, 105),
       title=f"Cooling of a metal rod (T₀ = {T0:g} °C, k = {K} /min, h = {H:g} min)")
ax.legend(frameon=False)
fig.tight_layout()
fig.savefig(os.path.join(OUT, "graph_temperature.png"), dpi=180)

# Figure 2: absolute error against time (log scale; error at t = 0 is zero)
fig, ax = plt.subplots(figsize=(8, 4.4))
for p in ORDERS:
    color, marker = STYLE[p]
    times, temps = solve(p)
    err = [abs(T - exact(t)) for t, T in zip(times, temps)]
    ax.semilogy(times[1:], err[1:], color=color, marker=marker, lw=2, ms=6,
                label=f"Taylor order {p}" + (" (Euler)" if p == 1 else ""))
ax.set(xlabel="Time (min)", ylabel="Absolute error (°C), log scale",
       ylim=(1e-4, 100), title=f"Absolute error of each Taylor order (h = {H:g} min)")
ax.legend(frameon=False, ncol=3, loc="upper center")
fig.tight_layout()
fig.savefig(os.path.join(OUT, "graph_error.png"), dpi=180)
print("TASK 6: graphs saved in", os.path.basename(OUT) + "/")
