"""
CSL Behring Canada - Project 1: Haegarda (C1-INH SC) Active HAE Patients & Attack-Free Rate SPC
Seed: 150
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import os

rng = np.random.default_rng(150)
n_pts = 24
months = np.arange(1, n_pts + 1)

BLUE   = "#1F4E79"
ORANGE = "#E36C09"
TEAL   = "#00B0A8"
RED    = "#C00000"
LGREY  = "#F2F2F2"

# --- XmR: Active HAE patients on SC prophylaxis ---
xbar = 84.2
scale = 10
data_xmr = rng.normal(xbar, scale * 0.45, n_pts)
data_xmr = np.clip(data_xmr, xbar - scale * 0.8, xbar + scale * 0.8)
data_xmr[3]  = 114.2   # ODB HAE SC listing + HAEI Canada
data_xmr[12] = 54.2    # COVID rare disease clinic
data_xmr[20] = 114.8   # pediatric label expansion

mr = np.abs(np.diff(data_xmr))
sigma = mr.mean() / 1.128
ucl_xmr = xbar + 3 * sigma
lcl_xmr = xbar - 3 * sigma

# --- p-Chart: 12-month attack-free rate ---
pbar = 0.784
n_p = 150
data_p = rng.normal(pbar, 0.022, n_pts)
data_p = np.clip(data_p, pbar - 0.05, pbar + 0.05)
data_p[4]  = 0.684   # COVID stress-triggered HAE
data_p[13] = 0.884   # CSL Behring HAE nurse specialist
data_p[21] = 0.704   # lanadelumab competitor switch

sigma_p = np.sqrt(pbar * (1 - pbar) / n_p)
ucl_p = pbar + 3 * sigma_p
lcl_p = pbar - 3 * sigma_p

fig, axes = plt.subplots(1, 2, figsize=(11.5, 4))
fig.patch.set_facecolor(LGREY)
for ax in axes: ax.set_facecolor(LGREY)

def ooc(v, u, l): return (v > u) | (v < l)

ax = axes[0]
ax.plot(months, data_xmr, color=BLUE, marker='o', ms=5, lw=1.6, zorder=3)
ax.axhline(xbar,    color=TEAL,   lw=1.4, ls='--', label=f'X-bar={xbar:.1f}')
ax.axhline(ucl_xmr, color=ORANGE, lw=1.2, ls='--', label=f'UCL={ucl_xmr:.1f}')
ax.axhline(lcl_xmr, color=ORANGE, lw=1.2, ls='--', label=f'LCL={lcl_xmr:.1f}')
ax.scatter(months[ooc(data_xmr, ucl_xmr, lcl_xmr)], data_xmr[ooc(data_xmr, ucl_xmr, lcl_xmr)], color=RED, s=60, zorder=5)
ax.set_title("Haegarda Active HAE Patients (XmR)", fontsize=11, color=BLUE, fontweight='bold')
ax.set_xlabel("Month", fontsize=9); ax.set_ylabel("Active Patients", fontsize=9)
ax.legend(fontsize=7.5); ax.grid(True, alpha=0.3)

ax = axes[1]
ax.plot(months, data_p, color=BLUE, marker='o', ms=5, lw=1.6, zorder=3)
ax.axhline(pbar,  color=TEAL,   lw=1.4, ls='--', label=f'p-bar={pbar:.3f}')
ax.axhline(ucl_p, color=ORANGE, lw=1.2, ls='--', label=f'UCL={ucl_p:.3f}')
ax.axhline(lcl_p, color=ORANGE, lw=1.2, ls='--', label=f'LCL={lcl_p:.3f}')
ax.scatter(months[ooc(data_p, ucl_p, lcl_p)], data_p[ooc(data_p, ucl_p, lcl_p)], color=RED, s=60, zorder=5)
ax.set_title("12-Month HAE Attack-Free Rate (p-chart)", fontsize=11, color=BLUE, fontweight='bold')
ax.set_xlabel("Month", fontsize=9); ax.set_ylabel("Attack-Free Rate", fontsize=9)
ax.legend(fontsize=7.5); ax.grid(True, alpha=0.3)

plt.tight_layout()
out = os.path.join(os.path.dirname(__file__), "chart_p1.png")
plt.savefig(out, dpi=150, bbox_inches='tight')
plt.close()
print(f"Saved: {out}")
