![Signal Research Lab Banner](https://signalresearchlab-dotcom.github.io/signalresearchlab-dotcom//signalresearchlab-dotcom)








# Signal Research Lab (SRL) — RF & DSP Reverse Engineering

**SIGINT • ELINT • FISINT • Software-Defined Radio (SDR) • Physical-Layer Protocol Forensics**

**Principal RF & DSP Reverse-Engineering Engineer:** **Shahnawaz Khurram** (`LLB • B.Com • CIT`) — Karachi, Pakistan | Mobile: `+92 333 2522802` | [**View Full Executive CV (`CV.md`)**](./CV.md)

[![Interactive Web Portfolio](https://img.shields.io/badge/INTERACTIVE%20WEB%20PORTFOLIO-LIVE%20DEMO-06B6D4?style=for-the-badge&logo=googlechrome&logoColor=white&labelColor=1E293B)](https://signalresearchlab-dotcom.github.io/signalresearchlab-dotcom/) [![Full CV](https://img.shields.io/badge/FULL%20CV-CV.MD-10B981?style=for-the-badge&logo=readthedocs&logoColor=white&labelColor=1E293B)](https://signalresearchlab-dotcom.github.io/signalresearchlab-dotcom//signalresearchlab-dotcom/signalresearchlab-dotcom/blob/main/CV.md)


Welcome to **Signal Research Lab** — an independent RF signal processing, wireless protocol reverse engineering, and digital communications engineering practice specializing in turning raw complex IQ baseband captures into verified, actionable intelligence.

---

### Core Engineering Capabilities
* **Physical-Layer RF Forensics:** Raw IQ integrity auditing, Carrier Frequency Offset (CFO) estimation & removal, matched-filter preamble detection, and burst SNR / link-budget characterization.
* **Protocol Reverse Engineering:** Bit-level demodulation (`2-PPM`, `OOK`, `FSK`, `BPSK/QPSK`), `CRC-24` syndrome error recovery, Compact Position Reporting (`CPR`) geolocation, and custom packet framing.
* **Electronic Intelligence (ELINT):** Hardware crystal oscillator fingerprinting, emitter clock-drift profiling, and aerodynamic / kinematic trajectory reconstruction.
* **High-Performance Implementation:** Rapid prototyping in **Python / NumPy** paired with low-latency **C++17** real-time DSP engines on **Linux CLI**.

---

### Featured Production Repositories

| Project | Domain | Key Deliverables |
| :--- | :--- | :--- |
| [**gnss-anti-jam-crpa-spoofing-forensics-bench**](https://signalresearchlab-dotcom.github.io/signalresearchlab-dotcom//signalresearchlab-dotcom/gnss-anti-jam-crpa-spoofing-forensics-bench) | GNSS Anti-Jam / EW | 4-Element CRPA spatial nulling (>19 dB suppression, +14.9 dB SNR gain) & SQM meaconing spoofing forensics (6/6 pytest) |
| [**fmcw-mimo-automotive-radar-4d-pointcloud-bench**](https://signalresearchlab-dotcom.github.io/signalresearchlab-dotcom//signalresearchlab-dotcom/fmcw-mimo-automotive-radar-4d-pointcloud-bench) | Automotive 4D Radar | `77 GHz` FMCW MIMO 2D Range-Doppler `OS-CFAR`, virtual-array DoA & 4D point-cloud (`5/5 pytest`) |
| [**leo-satcom-dvb-s2x-ldpc-acm-modem-bench**](https://signalresearchlab-dotcom.github.io/signalresearchlab-dotcom//signalresearchlab-dotcom/leo-satcom-dvb-s2x-ldpc-acm-modem-bench) | LEO Satcom / 5G NTN | DVB-S2X `16-APSK`, LEO Doppler-rate PLL, sparse `LDPC` belief-propagation decoder & `ACM` (`5/5 pytest`) |
| [**cognitive-anti-jam-fhss-cyclostationary-lpi-radar-bench**](https://signalresearchlab-dotcom.github.io/signalresearchlab-dotcom//signalresearchlab-dotcom/cognitive-anti-jam-fhss-cyclostationary-lpi-radar-bench) | Cognitive EW / LPI | Sub-noise (`-8 dB`) cyclostationary `SCD` LPI detector, blind `FHSS` de-hopper & `Q-Learning` anti-jammer (`5/5 pytest`) |
| [**adaptive-beamforming-mvdr-music-doa-bench**](https://signalresearchlab-dotcom.github.io/signalresearchlab-dotcom//signalresearchlab-dotcom/adaptive-beamforming-mvdr-music-doa-bench) | Phased-Array EW / DoA | 16-ULA `MVDR/Capon` adaptive null-steering (`>46 dB` jammer nulls) & `MUSIC` DoA (`5/5 pytest`) |
| [**mimo-ofdm-channel-estimation-and-mmse-precoding-bench**](https://signalresearchlab-dotcom.github.io/signalresearchlab-dotcom//signalresearchlab-dotcom/mimo-ofdm-channel-estimation-and-mmse-precoding-bench) | 5G/6G MIMO-OFDM | `4x4` Bayesian MMSE channel estimation (`+6.79 dB` gain) & closed-loop SVD `16-QAM` precoding (`5/5 pytest`) |
| [**sar-range-doppler-pga-autofocus-engine**](https://signalresearchlab-dotcom.github.io/signalresearchlab-dotcom//signalresearchlab-dotcom/sar-range-doppler-pga-autofocus-engine) | Airborne Radar / SAR | X-Band (`9.65 GHz`) 2D SAR Range-Doppler RCMC & blind Phase Gradient Autofocus (`PGA`, `5/5 pytest`) |
| [**uwb-ieee802154z-hrp-ranging-forensics**](https://signalresearchlab-dotcom.github.io/signalresearchlab-dotcom//signalresearchlab-dotcom/uwb-ieee802154z-hrp-ranging-forensics) | Secure UWB / Automotive | IEEE 802.15.4z HRP First-Path CIR (`8.08 cm` error), cryptographic STS anti-spoofing & DS-TWR (`5/5 pytest`) |
| [**rf-pa-dpd-and-iq-imbalance-calibration-bench**](https://signalresearchlab-dotcom.github.io/signalresearchlab-dotcom//signalresearchlab-dotcom/rf-pa-dpd-and-iq-imbalance-calibration-bench) | RF Transceiver / DPD | Memory-Polynomial DPD (`K=5, M=3`) & widely-linear I/Q calibration for `64-QAM OFDM` (`1.23%` EVM, `5/5 pytest`) |
| [**wideband-pfb-channelizer-burst-forensics**](https://signalresearchlab-dotcom.github.io/signalresearchlab-dotcom//signalresearchlab-dotcom/wideband-pfb-channelizer-burst-forensics) | Wideband SIGINT / PFB | 16 MSPS 8-ch PFB channelizer, `SIGNAL/NOISE/UNCERTAIN` burst gating, `99%` OBW & PAPR CCDF (`5/5 pytest`) |
| [**ccsds-deep-space-telemetry-receiver**](https://signalresearchlab-dotcom.github.io/signalresearchlab-dotcom//signalresearchlab-dotcom/ccsds-deep-space-telemetry-receiver) | Deep-Space Telemetry / FEC | CCSDS 131.0-B-5 QPSK receiver, Doppler/Costas PLL, ASM sync, soft/hard K=7 Viterbi & GF(2^8) RS(255,223) (`5/5 pytest`) |
| [**adsb-1090mhz-rf-forensics**](https://signalresearchlab-dotcom.github.io/signalresearchlab-dotcom//signalresearchlab-dotcom/adsb-1090mhz-rf-forensics) | Aviation SIGINT / SDR | 404 CRC-24 frames, 31 aircraft, Global+Local CPR GPS radar, interactive Leaflet map & PDF case study |
| [**transponder-elint-rf-fingerprinting**](https://signalresearchlab-dotcom.github.io/signalresearchlab-dotcom//signalresearchlab-dotcom/transponder-elint-rf-fingerprinting) | Electronic Intelligence (ELINT) | Per-emitter crystal oscillator CFO signatures (`-23.7` to `+199.8 kHz`), SNR vs. slant range & flight phase |
| [**aviation-traffic-kinematics-analyzer**](https://signalresearchlab-dotcom.github.io/signalresearchlab-dotcom//signalresearchlab-dotcom/aviation-traffic-kinematics-analyzer) | Airspace & Flight Dynamics | Specific Energy Altitude ($H_e$), climb/descent gradients (`ft/NM`), polar heading rose & channel duty cycle |
| [**mode-s-crc24-pulse-demodulator-benchmark**](https://signalresearchlab-dotcom.github.io/signalresearchlab-dotcom//signalresearchlab-dotcom/mode-s-crc24-pulse-demodulator-benchmark) | Digital Comms & Coding | Live 12 MHz 2-PPM eye-diagram reconstruction & confidence-guided soft-decision CRC-24 recovery |
| [**cpp-realtime-modes-crc24-engine**](https://signalresearchlab-dotcom.github.io/signalresearchlab-dotcom//signalresearchlab-dotcom/cpp-realtime-modes-crc24-engine) | Industrial C++17 DSP | Zero-dependency `-O3` C++17 Mode-S bit slicer, `0xFFF409` CRC-24 engine & throughput benchmark |
| [**inmarsat-d-satellite-32mfsk-decoder**](https://signalresearchlab-dotcom.github.io/signalresearchlab-dotcom//signalresearchlab-dotcom/inmarsat-d-satellite-32mfsk-decoder) | Satellite SIGINT / L-Band | 1537.996 MHz Inmarsat-D 32-MFSK (20 Hz grid, 4 sym/s), 160-bit frame sync & GF(2) state-machine decoder |
| [**inmarsat-d-gf2-state-machine-codec**](https://signalresearchlab-dotcom.github.io/signalresearchlab-dotcom//signalresearchlab-dotcom/inmarsat-d-gf2-state-machine-codec) | Satellite Coding Theory | Inmarsat-D GF(2) affine generator codec (0/480 bit errors), RS(31,15) GF(32) engine & unit tests |
| srl-blind-iq-forensics-suite | Baseband RF Forensics | Blind IQ envelope burst gating, sub-Hz CFO centering & Parseval/ENBW spectral leakage suite |

---

### Proprietary 6-Stage SIGINT & DSP Architecture (`PART-A` → `PART-F`)
* **PART-A (Evidence Acquisition & Preservation):** Forensic IQ intake, SHA-256 chain-of-custody hashing & format validation.
* **PART-B (Advanced Pre-Demodulation):** Sub-Hz CFO recovery, I/Q imbalance compensation & adaptive burst gating.
* **PART-C (Demodulation Readiness):** Baud-rate estimation, matched-filter synthesis & link-budget SNR profiling.
* **PART-D (Multi-Domain Demodulation):** Coherent/non-coherent `FSK/MFSK`, `2-PPM`, `PSK` & `OOK` engines.
* **PART-E (Digital Recovery Pipeline):** Symbol timing recovery, soft-decision bit slicing & frame synchronization.
* **PART-F (Protocol Reverse Engineering):** Galois-field (`GF(2)` / `GF(2^m)`) parity solvers & automated state-machine extraction.
*(Core framework source maintained in a private repository; live demos available during technical interviews.)*

### Technical Stack
`Python` • `NumPy / SciPy` • `C++17` • `Linux / Bash` • `GNU Radio / RTL-SDR` • `FFT / Spectral Analysis` • `GeoJSON / Leaflet`

**Direct Inquiries & Consulting:** `signalresearchlab@gmail.com` | Karachi, Pakistan

---

## Consulting, Custom R&D & Research Collaboration

![Signal Research Lab — Consulting & Collaboration](https://signalresearchlab-dotcom.github.io/signalresearchlab-dotcom//signalresearchlab-dotcom)
