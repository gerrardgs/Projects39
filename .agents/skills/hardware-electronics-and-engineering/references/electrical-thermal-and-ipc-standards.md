# Electrical, Thermal, PCB, and Quality Standards Reference

Verified equations and standards pointers for [`hardware-electronics-and-engineering`](../SKILL.md) and [`physical-manufacturing-and-production-ops`](../../physical-manufacturing-and-production-ops/SKILL.md). Always cross-check against the exact component MPN datasheet.

---

## 1. Core Electrical & Thermal Design Equations

1. **Junction Temperature & Thermal Derating**:
   $$T_J = T_A + P_D \cdot R_{\theta JA}$$
   - Keep $T_J$ at least **$20\text{--}25\,^\circ\text{C}$ below** the datasheet maximum (e.g., $\le 100\,^\circ\text{C}$ on a $125\,^\circ\text{C}$-rated IC) at worst-case enclosure internal ambient $T_A$ (note: sealed enclosure internal air is often $10\text{--}20\,^\circ\text{C}$ hotter than room ambient!).
   - Note that datasheet $R_{\theta JA}$ assumes a specific JEDEC (`JESD51`) copper test coupon; small copper pads run significantly hotter.

2. **Linear Regulator (LDO) vs Buck Converter Loss**:
   - LDO heat dissipation: $P_{\text{LDO}} = (V_{\text{IN}} - V_{\text{OUT}}) \cdot I_{\text{LOAD}} + V_{\text{IN}} \cdot I_Q$. (Dropping $12\,\text{V} \to 3.3\,\text{V}$ at $0.5\,\text{A}$ burns **$4.35\,\text{W}$**—unusable in an SOT-223/SOT-23 without burning up; switch to a synchronous buck converter!).

3. **MOSFET Conduction + Switching Loss Estimate**:
   $$P_{\text{MOSFET}} \approx I_{\text{RMS}}^2 \cdot R_{\text{DS(on)}}(T_J) + \frac{1}{2} V_{\text{DS}} \cdot I_{\text{D}} \cdot (t_r + t_f) \cdot f_{\text{SW}}$$
   - Remember $R_{\text{DS(on)}}$ at $100\,^\circ\text{C}$ is typically **$1.4\times\text{ to }1.8\times$ higher** than the $25\,^\circ\text{C}$ headline value, and confirm $R_{\text{DS(on)}}$ is specified at your actual gate-drive voltage ($3.3\,\text{V}$ logic-level gate vs $10\,\text{V}$ gate!).

4. **$I^2C$ Pull-Up Resistor Bounds (`UM10204` NXP I2C-bus Specification)**:
   $$R_{p(\min)} = \frac{V_{\text{DD}} - V_{\text{OL}(\max)}}{I_{\text{OL}}}, \qquad R_{p(\max)} = \frac{t_r}{0.8473 \cdot C_b}$$
   - At $V_{\text{DD}} = 3.3\,\text{V}$, $I_{\text{OL}} = 3\,\text{mA}$, $V_{\text{OL}} = 0.4\,\text{V}$: $R_{p(\min)} \approx 967\,\Omega$. For Fast-Mode ($400\,\text{kHz}$, $t_r = 300\,\text{ns}$) with bus capacitance $C_b = 100\,\text{pF}$: $R_{p(\max)} \approx 3.54\,\text{k}\Omega$ (so $2.2\,\text{k}\Omega$ fits, while the common $4.7\,\text{k}\Omega$ value meets the $300\,\text{ns}$ limit only up to about $75\,\text{pF}$, and internal $40\,\text{k}\Omega$ MCU pull-ups fail at $400\,\text{kHz}$).

5. **Ceramic Capacitor DC-Bias & Voltage Derating**:
   - Class II MLCCs (`X7R`, `X5R`) in tiny packages (`0402`, `0603`) can lose **$50\%\text{--}80\%$ of their effective capacitance** near rated DC voltage! Choose voltage rating $\ge 2\times V_{\text{rail}}$ (and verify the manufacturer's DC-bias curve for switching-regulator output stability); use `C0G/NP0` for precision filters, oscillators, and RF.

---

## 2. Authoritative Hardware & Manufacturing Standards Index

| Standard | Domain & Scope |
| :--- | :--- |
| **IPC-2221B / IPC-2152** | Generic PCB design rules, electrical clearance/creepage, and conductor current-carrying capacity vs temperature rise |
| **IPC-7351B / IPC-A-610** | Surface-mount land pattern footprints and Acceptability of Electronic Assemblies visual inspection criteria |
| **IEC 61000-4-2** | Electrostatic Discharge (`ESD`) immunity testing (`+/- 4 kV` contact / `+/- 8 kV` air typical commercial baseline) |
| **IEC 62368-1** | Audio/video, IT, and communication technology equipment safety (succeeded IEC 60950-1) |
| **UN 38.3 & IEC 62133-2** | Mandatory lithium-ion / lithium-polymer battery transport and cell/pack safety certification |
| **RoHS / REACH & FCC Part 15 / CE RED** | Hazardous substance compliance and unintentional/intentional RF radiator emissions |
| **ISO 2859-1:2026 (compare ANSI/ASQ Z1.4)** | Sampling procedures for inspection by attributes (**AQL**: typically `0` Critical, `AQL 0.65–1.5` Major, `AQL 2.5–4.0` Minor) |
