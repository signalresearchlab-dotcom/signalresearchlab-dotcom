#!/usr/bin/env python3
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle

fig = plt.figure(figsize=(16, 4.5), dpi=150, facecolor="#060b16")
ax = fig.add_axes([0, 0, 1, 1], facecolor="#060b16")
ax.set_xlim(0, 16)
ax.set_ylim(0, 4.5)
ax.axis("off")

# Subtle engineering grid
for gx in np.linspace(0.4, 15.6, 39):
    ax.axvline(gx, color="#1e293b", lw=0.45, alpha=0.45)
for gy in np.linspace(0.3, 4.2, 14):
    ax.axhline(gy, color="#1e293b", lw=0.45, alpha=0.45)

# Outer glowing border frame
frame = FancyBboxPatch((0.25, 0.22), 15.5, 4.06, boxstyle="round,pad=0.05,rounding_size=0.18",
                       linewidth=1.5, edgecolor="#38bdf8", facecolor="#0b1324", alpha=0.72)
ax.add_patch(frame)

# Left decorative radar / I-Q constellation emblem
cx, cy = 2.05, 2.25
for r, col, al in [(1.35, "#38bdf8", 0.25), (0.95, "#38bdf8", 0.45), (0.55, "#f59e0b", 0.65)]:
    ax.add_patch(Circle((cx, cy), r, fill=False, edgecolor=col, lw=1.2, alpha=al, linestyle="--" if r > 1.0 else "-"))
ax.plot([cx - 1.45, cx + 1.45], [cy, cy], color="#38bdf8", lw=0.7, alpha=0.4)
ax.plot([cx, cx], [cy - 1.45, cy + 1.45], color="#38bdf8", lw=0.7, alpha=0.4)

# Simulated QPSK / 16-QAM constellation clusters inside radar ring
rng = np.random.default_rng(1090)
for qx in [-0.55, 0.55]:
    for qy in [-0.55, 0.55]:
        pts_x = cx + qx + rng.normal(0, 0.06, 28)
        pts_y = cy + qy + rng.normal(0, 0.06, 28)
        ax.scatter(pts_x, pts_y, s=9, color="#38bdf8", alpha=0.85, zorder=5)

# Background RF spectrum & burst waveform across bottom
x_rf = np.linspace(3.9, 15.3, 1200)
env = (
    0.42 * np.exp(-((x_rf - 6.2) / 0.35) ** 2)
    + 0.65 * np.exp(-((x_rf - 9.6) / 0.28) ** 2)
    + 0.48 * np.exp(-((x_rf - 13.1) / 0.40) ** 2)
    + 0.08
)
carrier = env * np.sin(2 * np.pi * 14.0 * x_rf) + 0.85
ax.plot(x_rf, carrier, color="#38bdf8", lw=1.1, alpha=0.55)
ax.fill_between(x_rf, 0.45, carrier, color="#38bdf8", alpha=0.08)

# Main Title & Tagline
ax.text(4.0, 3.30, "SIGNAL RESEARCH LAB", fontsize=31, fontweight="bold", color="#f8fafc", family="sans-serif")
ax.text(4.02, 2.75, "RF & DSP SIGNAL REVERSE ENGINEERING   •   SIGINT   •   ELINT   •   FISINT",
        fontsize=11.5, fontweight="bold", color="#38bdf8", family="monospace")
ax.text(4.02, 2.25, "Physical-Layer IQ Forensics  |  Wireless Protocol Decoding  |  Python, NumPy & C++17",
        fontsize=10.5, color="#cbd5e1", family="sans-serif")

# Tech Pill Badges
badges = [
    ("1090 MHz ADS-B", "#0284c7"),
    ("GNSS / GPS L1", "#059669"),
    ("ELINT FINGERPRINTING", "#d97706"),
    ("C++17 REAL-TIME DSP", "#7c3aed"),
]
bx = 4.02
for label, bg in badges:
    w = len(label) * 0.125 + 0.35
    pill = FancyBboxPatch((bx, 1.48), w, 0.42, boxstyle="round,pad=0.02,rounding_size=0.12",
                          facecolor=bg, edgecolor="none", alpha=0.88)
    ax.add_patch(pill)
    ax.text(bx + w / 2.0, 1.69, label, color="white", fontsize=8.8, fontweight="bold", ha="center", va="center", family="monospace")
    bx += w + 0.22

fig.savefig("srl_github_banner.png", dpi=150)
plt.close(fig)
print("Banner generated -> srl_github_banner.png")
