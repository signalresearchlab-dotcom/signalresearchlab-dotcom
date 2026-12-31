# SHAHNAWAZ KHURRAM
**RF & DSP Reverse-Engineering Engineer | Software-Defined Radio (SDR) • SIGINT / ELINT • Satellite & Aviation Telemetry**  
**Organization:** Signal Research Lab (Founder & Principal RF Researcher)  
**Location:** Karachi, Pakistan | **Mobile:** +92 333 2522802 | **Email:** signalresearchlab@gmail.com  
**GitHub Portfolio:** [@signalresearchlab-dotcom](https://github.com/signalresearchlab-dotcom) (35 Public Production Repositories)

[![Interactive Web Portfolio](https://img.shields.io/badge/INTERACTIVE%20WEB%20PORTFOLIO-LIVE%20DEMO-06B6D4?style=for-the-badge&logo=googlechrome&logoColor=white&labelColor=1E293B)](https://signalresearchlab-dotcom.github.io/signalresearchlab-dotcom/) [![Full CV](https://img.shields.io/badge/FULL%20CV-CV.MD-10B981?style=for-the-badge&logo=readthedocs&logoColor=white&labelColor=1E293B)](https://github.com/signalresearchlab-dotcom/signalresearchlab-dotcom/blob/main/CV.md)

---

### EXECUTIVE SUMMARY
Results-driven **RF Signal Processing & Physical-Layer Protocol Reverse-Engineering Engineer** and **Founder of Signal Research Lab**, specializing in transforming raw complex IQ baseband captures into verified intelligence across **Geostationary L-Band Satellite (`1537.996 MHz Inmarsat-D/D+`)** and **Aviation (`1090 MHz Mode-S / ADS-B`)** domains. Capabilities include blind Carrier Frequency Offset (CFO) recovery, multi-tone MFSK/2-PPM demodulation, Galois-field (`GF(2)` / `GF(2^5)`) and Reed-Solomon forensics, hardware crystal oscillator fingerprinting, and zero-dependency **C++17** / **Python** real-time DSP. Combines technical execution with formal credentials (**LLB, B.Com, CIT**), bringing discipline in audit traceability and spectrum compliance.

---

### QUANTIFIED ENGINEERING BENCHMARKS (LIVE CAPTURE VERIFIED)

| Domain & Signal | Key Engineering Achievement | Verified Metric |
| :--- | :--- | :--- |
| **L-Band Satellite (`1537.996 MHz`)** | Blind CFO recovery & 32-MFSK (`20.0 Hz` grid) demodulation | **`+85.38 Hz` CFO removed • `33.25 dB` median SNR** |
| **Satellite Coding Theory** | Minimal-weight `GF(2)` affine generator matrix across 6 frames | **`0 / 480` tail bit errors (`100%` closure)** |
| **Aviation SIGINT (`1090 MHz`)** | Mode-S / ADS-B `2-PPM` demodulation, CRC-24 & CPR geolocation | **`404` CRC-24 frames • `31` live aircraft tracked** |
| **Electronic Intelligence (ELINT)** | Per-transponder hardware crystal oscillator CFO signature profiling | **`-23.7 kHz` to `+199.8 kHz` emitter drift span** |
| **Baseband Spectral Forensics** | Machine-precision Parseval energy audit & 41-window ENBW profiling | **`1.62e-16` relative energy conservation error** |

---

### CORE TECHNICAL & ENGINEERING COMPETENCIES
* **RF & Baseband DSP:** Complex IQ Integrity Auditing (`cf32`, `cu8`, `cs16`), Sub-Hz CFO Estimation & Removal, Parseval-Verified Spectral Analysis, Welch PSD, Adaptive Noise-Floor Burst Segmentation, Matched-Filter Preamble Correlation.
* **Modulation & Channel Coding:** 32-MFSK, 2-PPM, GMSK, Reed-Solomon `RS(31,15)` over `GF(2^5)`, Minimal-Weight `GF(2)` Affine Generator & Parity-Check Forensics, Mode-S CRC-24 (`0xFFF409`) Syndrome Recovery.
* **SIGINT / ELINT & Telemetry:** Inmarsat-D / D+ Downlink Forensics, ADS-B Extended Squitter (`DF17/18`), Global & Local Compact Position Reporting (CPR) Geolocation, Hardware Crystal Oscillator Fingerprinting, Flight Kinematics ($H_e$).
* **Software & Systems:** Python (`NumPy`, `SciPy`, `Matplotlib`), Modern C++17 (`-O3` zero-dependency real-time DSP), Linux CLI / Bash Automation, GNU Radio, RTL-SDR, Automated Unit Testing, Git / GitHub, Leaflet / GeoJSON Visualization.

---

### INDUSTRIAL EXPERIENCE & RESEARCH LEADERSHIP

**Founder & Principal RF / DSP Reverse-Engineering Engineer — Signal Research Lab**  
*Karachi, Pakistan | 2024 – Present*
* Architected and deployed **32 open-source, unit-tested RF/DSP & SIGINT production repositories** under `@signalresearchlab-dotcom`.
* Established a repeatable **5-Stage Blind RF Reverse-Engineering Methodology**: Baseband IQ Audit → Sub-Hz CFO Recovery → Orthogonal Tone/Pulse Demodulation → Frame Sync & Syndrome Extraction → Automated Unit Testing & Reporting.

---

### FEATURED PRODUCTION REPOSITORIES (`@signalresearchlab-dotcom`)
1. **`gnss-anti-jam-crpa-spoofing-forensics-bench`** — GPS L1 C/A 4-Element CRPA Spatial Anti-Jamming (`>19 dB` suppression, `23.87 dB` CRPA SNR) & SQM Meaconing Spoofing Forensics (`6/6 pytest`).
2. **`fmcw-mimo-automotive-radar-4d-pointcloud-bench`** — `77 GHz` FMCW MIMO Automotive 4D Imaging Radar: 2D Range-Doppler `OS-CFAR`, Virtual-Array Azimuth & 4D Cartesian Point-Cloud (`5/5 pytest`).
3. **`leo-satcom-dvb-s2x-ldpc-acm-modem-bench`** — LEO Satcom & 5G NTN Modem: DVB-S2X `4+12` `16-APSK`, Doppler-Rate PLL (`+28.5 kHz`, `-4.2 kHz/s`), Sparse `LDPC` Soft Decoder & `ACM` Bench (`5/5 pytest`).
4. **`cognitive-anti-jam-fhss-cyclostationary-lpi-radar-bench`** — Cognitive Electronic Warfare: Cyclostationary `SCD` Sub-Noise LPI Detector (`-8 dB` SNR), 4th-Power Blind `FHSS` De-Hopper (`<1 kHz` RMSE) & `Q-Learning` Anti-Jamming (`92.7%` PDR, `5/5 pytest`).
5. **`adaptive-beamforming-mvdr-music-doa-bench`** — 16-Element Phased-Array Adaptive Beamforming (`MVDR/Capon` null-steering `>46 dB`) & High-Resolution `MUSIC` DoA Estimation (`5/5 pytest`).
6. **`mimo-ofdm-channel-estimation-and-mmse-precoding-bench`** — `4x4` MIMO-OFDM Spatial Multiplexing, Bayesian Wiener/MMSE Channel Estimation (`+6.79 dB` gain over LS) & Closed-Loop SVD Eigenmode Precoding (`6.72%` 16-QAM EVM, `5/5 pytest`).
7. **`sar-range-doppler-pga-autofocus-engine`** — X-Band (`9.65 GHz`) Synthetic Aperture Radar (SAR) Range-Doppler Imaging (`RCMC`) & Blind Phase Gradient Autofocus (`PGA`) Engine (`+4.07 dB` contrast gain, `5/5 pytest`).
8. **`uwb-ieee802154z-hrp-ranging-forensics`** — IEEE 802.15.4z HRP UWB Secure ToA Ranging (`8.08 cm` First-Path CIR vs `139.4 cm` NLOS bias), STS Anti-Spoofing & DS-TWR (`0.002 cm` clock-drift error, `5/5 pytest`).
9. **`rf-pa-dpd-and-iq-imbalance-calibration-bench`** — RF Power Amplifier Memory-Polynomial DPD (`K=5, M=3`) & Widely-Linear I/Q Imbalance Calibration Bench for `64-QAM OFDM` (`1.23%` EVM, `-35.3 dB` NMSE, `5/5 pytest`).
10. **`wideband-pfb-channelizer-burst-forensics`** — 16 MSPS 8-Channel Polyphase Filterbank (`M=8`), `SIGNAL/NOISE/UNCERTAIN` Burst Segmentation, `99%` OBW & PAPR CCDF (`5/5 pytest`).
11. **`ccsds-deep-space-telemetry-receiver`** — CCSDS 131.0-B-5 QPSK Telemetry Receiver, Doppler/Costas PLL, Sliding ASM (`0x1ACFFC1D`) Sync, Soft/Hard `K=7` Viterbi & `GF(2^8)` `RS(255,223)` Decoder (`5/5 pytest`).
12. **`inmarsat-d-satellite-32mfsk-decoder`** — L-Band Satellite (`1537.996 MHz`) 32-MFSK Demodulator (`231/231` symbols locked).
13. **`inmarsat-d-gf2-state-machine-codec`** — Satellite `GF(2)` State-Machine Codec & `RS(31,15)` Engine (`0/80` bit errors).
14. **`adsb-1090mhz-rf-forensics`** — Aviation SIGINT, CRC-24 Decoder & CPR Interactive Leaflet Radar (`31` aircraft).
15. **`transponder-elint-rf-fingerprinting`** — ELINT Emitter Profiling & Crystal Oscillator Drift Analysis.
16. **`aviation-traffic-kinematics-analyzer`** — Airspace & Flight Dynamics Engine ($H_e$ and climb gradients).
17. **`cpp-realtime-modes-crc24-engine`** — Industrial C++17 `-O3` Real-Time DSP Engine & Eye-Diagram Benchmarks.
18. **`noaa-apt-vhf-satellite-iq-forensics`** — NOAA APT (`137 MHz`) VHF Weather Satellite IQ Reverse Engineering (`-19.52 Hz/s` LEO Doppler, `2400.88 Hz` AM Hilbert demod & Dual Sync-A/B `r = 0.9432` image decommutation).
19. **`rf-smith-chart-impedance-matching-analyzer`** — Microwave & RF Smith Chart Conjugate Impedance Matching & `S11/S21` VNA Analyzer (`VSWR 1.00` at `2.45 GHz`).
20. **`analog-rf-frontend-cascade-analyzer`** — Analog RF Front-End Cascade Analyzer (`2.94 dB` Friis NF, `-3.02 dBm` IIP3, `72.03 dB` SFDR & two-tone IMD3 spectrum).
21. **`rf-music-aoa-direction-finding-engine`** — Multi-Antenna Phase-Interferometer & `MUSIC` Super-Resolution AoA Direction-Finding Engine (`0.0°` sub-Rayleigh bearing error).
22. **`maritime-ais-vhf-gmsk-vessel-tracker`** — Maritime AIS (`161.975 MHz`) `9600 bps` GMSK Demodulator, HDLC CRC-16 Decoder & Coastal Vessel Radar (`6/6` CRC-valid vessels).
23. **`uav-fhss-mavlink-rf-forensics-engine`** — Counter-UAS / UAV `20 MSPS` FHSS Hop Tracker (`2.50 ms` dwell) & MAVLink v2 (`0xFD`) GFSK Telemetry Decoder (`0 / 4,480` bit errors).
24. **`fisint-pcm-fm-telemetry-decommutator`** — FISINT Multi-Subcarrier PCM/FM & IRIG-106 (`0xFAF320`) Telemetry Decommutator (`0 / 5,120` bit errors, `40/40` frames).
25. **`nr-5g-ofdm-pss-sss-cell-search-engine`** — 3GPP 5G NR (`FR1`) Blind OFDM CP Timing/CFO Sync & `PSS/SSS` Physical Cell ID (`PCI 428`) Engine.
26. **`gnss-gps-l1-ca-acquisition-tracking-engine`** — GPS L1 C/A (`1575.42 MHz`) IS-GPS-200 Gold-Code 2D Acquisition (`0.0 Hz` / `0.00 chip` error) & Costas PLL/DLL Receiver.
27. **`passive-bistatic-radar-low-rcs-forensics`** — Passive Bistatic Radar (`PBR`) ECA Clutter Suppressor (`39.9 dB`) & 2D Range-Doppler CAF Low-RCS Target Detector.
28. **`elint-radar-pdw-deinterleaver`** — Electronic Warfare `20 MSPS` Radar PDW Extractor (`21.0 ns` TOA), CDIF PRI De-interleaver & Intra-Pulse AMC.
29. **`srl-blind-iq-forensics-suite` & `rf-iq-signal-integrity-and-cfo-profiler`** — Baseband RF Forensics & Parseval Auditing.

---

### EDUCATION, CREDENTIALS & CORE STRENGTHS
* **Bachelor of Laws (LLB)** — Legal & Regulatory Governance, RF Spectrum Compliance Awareness & Audit Documentation.
* **Bachelor of Commerce (B.Com)** — Quantitative Data Analysis, Project Operations & Commercial Management.
* **Certificate in Information Technology (CIT)** — Computer Systems Architecture, Networking & Linux CLI Administration.
* **Languages:** English (Technical & Legal Fluency), Urdu (Native).

## Latest Flagship Projects (2026)

- **Physics-Informed Neural Network (PINN) & Subspace Cognitive EW Forensics (`pinn-cognitive-ew-cochannel-forensics`):** Parseval energy conservation (`< 1e-12` relative error), MUSIC subspace co-channel jammer localization (`< 2500 Hz`), and physics-constrained neural constellation recovery with 4 diagnostic plots and SHA-256 provenance.
- **4-Element GNSS CRPA Anti-Jamming & SQM Spoofing Forensics Bench (`gnss-anti-jam-crpa-spoofing-forensics-bench`):** Zero-copy C++17 (`pybind11`) spatial covariance kernel, MVDR dual-jammer null-steering (`19.15 dB` suppression, `+14.96 dB` PRN-7 SNR gain), and Signal Quality Monitoring (`SQM`) meaconing spoofing detection (`7/7 pytest`).
- **[sub-noise-floor-multi-emitter-iq-forensics](https://github.com)** — Sub-Noise Floor (`-12 dB SNR`) Multi-Emitter Blind IQ Detection, Coherent Integration & Spectral Kurtosis Forensics Suite.
- **[mode-s-crc24-pulse-demodulator-benchmark](https://github.com)** — Live 12 MSPS 1090 MHz 2-PPM Pulse Eye-Diagram Reconstruction & Confidence-Guided Soft-Decision Mode-S CRC-24 Syndrome Recovery Benchmark.
- radio-silent-uav-electro-optical-acoustic-fusion-bench — Passive Radio-Silent (RF-Dark) Autonomous UAV Detection & EKF Fusion Bench: C++17 (pybind11) 4-Mic Acoustic TDOA, HPS (168 Hz BPF), K-Band Micro-Doppler HERM & EO/IR EKF (7/7 pytest).
- **[srl-ai-uams](https:https:https://github.com)** — SRL AI-UAMS V1.3 Passive Counter-UAS / UAV Airspace Monitoring System: RF IQ Welch PSD & GUM U95 SNR, Acoustic Rotor Harmonics, 4/3-Earth Radio-Horizon/FSPL Physics & Anti-Fabrication Governance (`8/8 pytest`).
