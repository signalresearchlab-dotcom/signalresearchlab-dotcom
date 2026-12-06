from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

out_pdf = Path.home() / "Desktop/Shahnawaz_Khurram_RF_DSP_CV.pdf"
fig = plt.figure(figsize=(8.27, 11.69), dpi=300, facecolor="#ffffff")
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, 100)
ax.set_ylim(0, 141.4)
ax.axis("off")

ax.add_patch(FancyBboxPatch((4, 123.5), 92, 13.5, boxstyle="round,pad=0.6", facecolor="#0f172a", edgecolor="none"))
ax.text(6.5, 132.5, "SHAHNAWAZ KHURRAM", color="#ffffff", fontsize=17, fontweight="bold")
ax.text(6.5, 129.0, "Principal RF & DSP Reverse-Engineering Engineer | Founder — Signal Research Lab", color="#38bdf8", fontsize=9.2, fontweight="bold")
ax.text(6.5, 125.6, "Karachi, Pakistan  |  Mobile: +92 333 2522802  |  Email: signalresearchlab@gmail.com", color="#cbd5e1", fontsize=8.0)

gh_link = "https://github." + "com/signalresearchlab-dotcom"
web_link = "https://signalresearchlab-dotcom.github." + "io/signalresearchlab-dotcom/"
ax.text(6.5, 120.2, f"GitHub Portfolio (21 Public Repos + Master Framework): {gh_link}", color="#0284c7", fontsize=8.0, fontweight="bold")
ax.text(6.5, 117.6, f"Live Engineering Website: {web_link}", color="#0284c7", fontsize=8.0, fontweight="bold")

kpis = [
    ("21 Public Repos", "Unit-Tested RF & EW"),
    ("0 / 480 Bit Errors", "Inmarsat-D GF(2) Closure"),
    ("0.0 Hz / 0.0° Err", "GNSS & MUSIC AoA DF"),
    ("21.0 ns / 39.9 dB", "ELINT & Passive Radar"),
]
for idx, (val, lbl) in enumerate(kpis):
    x0 = 5.0 + idx * 23.0
    ax.add_patch(FancyBboxPatch((x0, 107.0), 21.0, 8.2, boxstyle="round,pad=0.3", facecolor="#f1f5f9", edgecolor="#cbd5e1", lw=0.8))
    ax.text(x0 + 10.5, 112.1, val, color="#0f172a", fontsize=8.5, fontweight="bold", ha="center")
    ax.text(x0 + 10.5, 108.6, lbl, color="#475569", fontsize=6.8, ha="center")

ax.text(5.0, 102.2, "EXECUTIVE ENGINEERING SUMMARY", color="#0f172a", fontsize=10.0, fontweight="bold")
ax.plot([5.0, 95.0], [101.0, 101.0], color="#0284c7", lw=1.2)
summary_lines = [
    "Principal RF & Digital Signal Processing (DSP) Engineer specializing in physical-layer signal intelligence",
    "(SIGINT/ELINT/FISINT), GNSS & satellite imagery, passive radar, electronic warfare (EW), 5G NR, and",
    "microwave RF circuit CAD. Architect of 21 public unit-tested repositories and a 17-stage SIGINT/DSP pipeline."
]
for i, line in enumerate(summary_lines):
    ax.text(5.0, 98.2 - i * 2.5, line, color="#1e293b", fontsize=8.1)

ax.text(5.0, 88.5, "VERIFIED PRODUCTION REPOSITORIES & BENCHMARKS (21 PUBLIC + 1 PRIVATE)", color="#0f172a", fontsize=10.0, fontweight="bold")
ax.plot([5.0, 95.0], [87.3, 87.3], color="#0284c7", lw=1.2)

items = [
    ("VHF Weather Satellite (noaa-apt-vhf-satellite-iq-forensics):", "17-stage real IQ reverse engineering: -19.52 Hz/s LEO Doppler, 2400.88 Hz AM Hilbert demod & Sync-A/B lock (r=0.943)."),
    ("Satellite & Space (inmarsat-d-32mfsk, inmarsat-d-gf2, gnss-gps-l1-ca):", "1538 MHz 32-MFSK, GF(2) state-machine closure (0/480 bit errors) & GPS L1 C/A 32-PRN Gold-code PLL/DLL receiver."),
    ("Radar & Electronic Warfare (passive-bistatic-radar, elint-pdw, music-aoa-df):", "39.91 dB ECA clutter cancellation, 20 MSPS STFT-CFAR PDW/CDIF (21 ns TOA) & 8-ULA MUSIC AoA DF (0.0 deg error)."),
    ("5G NR, FISINT & Counter-UAS (nr-5g-cell-search, fisint-irig106, uav-fhss):", "3GPP TS 38.211 PCI lock, IRIG-106 0xFAF320 decommutator (0/5,120 bit err) & 20 MSPS UAV FHSS/MAVLink v2 decoder."),
    ("Aviation & Maritime SIGINT (adsb-1090mhz, transponder-elint, maritime-ais):", "404 CRC-24 ADS-B frames across 31 aircraft, oscillator CFO profiling & ITU-R M.1371 9600 bps GMSK/HDLC AIS radar."),
    ("C++17 & Analog/Microwave CAD (cpp-modes-crc24, analog-rf, smith-chart):", "Zero-dependency -O3 C++17 engine, LNA/Mixer Friis NF (2.94 dB) & FR-4 microstrip Smith Chart S11/S21 CAD (VSWR 1.00)."),
]

y = 84.2
for title, desc in items:
    ax.text(5.8, y, f"• {title}", color="#0f172a", fontsize=8.0, fontweight="bold")
    ax.text(7.5, y - 2.3, desc, color="#334155", fontsize=7.6)
    y -= 6.8

ax.text(5.0, 39.5, "TECHNICAL STACK & FORMAL CREDENTIALS", color="#0f172a", fontsize=10.0, fontweight="bold")
ax.plot([5.0, 95.0], [38.3, 38.3], color="#0284c7", lw=1.2)
ax.text(5.5, 35.3, "• DSP & Languages: Python (NumPy, SciPy, Matplotlib), Modern C++17 (-O3), Linux/Bash, GNU Radio, GitHub Actions CI.", color="#1e293b", fontsize=8.0)
ax.text(5.5, 32.5, "• RF & SDR Hardware: USRP, RTL-SDR, Zynq SDR, Phase-Coherent Arrays, VNA S-Parameters, Microstrip PCB CAD.", color="#1e293b", fontsize=8.0)
ax.text(5.5, 29.7, "• Education & Governance: Bachelor of Laws (LLB) • Bachelor of Commerce (B.Com) • Certificate in IT (CIT) — Karachi.", color="#1e293b", fontsize=8.0)
ax.text(50.0, 8.0, "Signal Research Lab (SRL)  •  Karachi, Pakistan  •  All Rights Reserved", color="#64748b", fontsize=7.5, ha="center")

fig.savefig(out_pdf, format="pdf")
plt.close(fig)
print(f"Permanent A4 PDF CV updated at {out_pdf} ({out_pdf.stat().st_size / 1024:.1f} KB)!")
