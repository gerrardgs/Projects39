# Electrical, Thermal, PCB, and Quality Standards Reference

Engineering estimates and standards pointers for [`hardware-electronics-and-engineering`](../SKILL.md) and [`physical-manufacturing-and-production-ops`](../../physical-manufacturing-and-production-ops/SKILL.md). Use the exact part datasheet and applicable product, jurisdiction and contract revisions. Require qualified review of safety-critical systems before construction or power-up.

---

## 1. Core Electrical & Thermal Design Equations

1. **Junction Temperature & Thermal Derating**:
   $$T_J = T_A + P_D \cdot R_{\theta JA}$$
   - Use an effective resistance for the actual board and operating conditions in this steady-state estimate. Choose a justified margin below the rated operating limit. For example, a 25 °C margin below a 125 °C limit sets a 100 °C design ceiling.
   - [TI’s thermal metrics guide](https://www.ti.com/lit/an/spra953d/spra953d.pdf) explains why a JEDEC test-board value cannot verify junction temperature on different copper, layout or airflow. Validate on representative hardware at the worst enclosure ambient and duty cycle.

2. **Linear Regulator (LDO) vs Buck Converter Loss**:
   - LDO heat dissipation: $P_{\text{LDO}} = (V_{\text{IN}} - V_{\text{OUT}}) \cdot I_{\text{LOAD}} + V_{\text{IN}} \cdot I_Q$. (Dropping $12\,\text{V} \to 3.3\,\text{V}$ at $0.5\,\text{A}$ dissipates **$4.35\,\text{W}$** plus the input-voltage times ground-current term. Compare the actual thermal budget with the measured losses of a suitable buck converter).

3. **MOSFET Conduction + Switching Loss Estimate**:
   $$P_{\text{MOSFET}} \approx I_{\text{RMS}}^2 \cdot R_{\text{DS(on)}}(T_J) + \frac{1}{2} V_{\text{DS}} \cdot I_{\text{D}} \cdot (t_r + t_f) \cdot f_{\text{SW}}$$
   - Use the on-resistance bound at actual gate drive and junction temperature. The overlap term assumes approximately linear hard-switching transitions. Include relevant gate-drive, reverse-recovery, capacitance and dead-time losses in the system budget.

4. **$I^2C$ Pull-Up Resistor Bounds for passive RC pull-ups (`UM10204` NXP I2C-bus Specification)**:
   $$R_{p(\min)} = \frac{V_{\text{DD}} - V_{\text{OL}(\max)}}{I_{\text{OL}}}, \qquad R_{p(\max)} = \frac{t_r}{0.8473 \cdot C_b}$$
   - At $V_{\text{DD}} = 3.3\,\text{V}$, $I_{\text{OL}} = 3\,\text{mA}$, $V_{\text{OL}} = 0.4\,\text{V}$: $R_{p(\min)} \approx 967\,\Omega$. For Fast-Mode ($400\,\text{kHz}$, $t_r = 300\,\text{ns}$) with bus capacitance $C_b = 100\,\text{pF}$: $R_{p(\max)} \approx 3.54\,\text{k}\Omega$ (so $2.2\,\text{k}\Omega$ fits, while the common $4.7\,\text{k}\Omega$ value meets the $300\,\text{ns}$ limit only up to about $75\,\text{pF}$, and $40\,\text{k}\Omega$ would give a rise time of about $3.39\,\mu\text{s}$ at $100\,\text{pF}$, exceeding the Fast-mode limit).

   Check tolerances, parallel pull-ups, the weakest sink, actual bus capacitance and measured rise time. See [TI’s derivation](https://www.ti.com/lit/an/slva689a/slva689a.pdf).

5. **Ceramic Capacitor DC-Bias & Voltage Derating**:
   - Class II MLCCs (`X7R`, `X5R`) may lose significant capacitance under bias. A [Murata example](https://www.murata.com/-/media/webrenewal/tool/library/common-pdf/note/note_dynamic-model_mi101e.ashx?cvid=20250514023759000000&la=en-us) approaches 80% reduction around 6 V. Verify minimum effective capacitance and regulator stability for the exact part across DC bias, tolerance, temperature and aging. A 2× voltage rating alone gives no such assurance.

---

## 2. Authoritative Hardware & Manufacturing Standards Index

| Standard | Domain & Scope |
| :--- | :--- |
| **IPC-2221 / IPC-2152** | Generic PCB design rules, electrical clearance/creepage, and conductor current-carrying capacity vs temperature rise |
| **IPC-7351 / IPC-7352 / IPC-A-610** | Surface-mount land pattern footprints and Acceptability of Electronic Assemblies visual inspection criteria |
| **IEC 61000-4-2** | Electrostatic Discharge (`ESD`) immunity testing with levels selected by the applicable product standard |
| **IEC 62368-1** | Audio/video, IT, and communication technology equipment safety (succeeded IEC 60950-1) |
| **UN 38.3 & IEC 62133-2** | Check [transport design tests and test summaries](https://www.phmsa.dot.gov/lithiumbatteries) separately from [portable rechargeable lithium cell and battery safety tests](https://webstore.iec.ch/en/publication/32662). Verify the market, product, transport mode and any applicable exemptions. |
| **RoHS / REACH & FCC Part 15 / CE RED** | Hazardous substance compliance and unintentional/intentional RF radiator emissions |
| **[ISO 2859-1:2026](https://www.iso.org/standard/2859-1) (compare ANSI/ASQ Z1.4)** | Define sample size, defect classes and acceptance/rejection numbers for the agreed plan. A critical-defect rule of `Ac = 0` rejects on the first observed defect. It does not establish an AQL of zero or guarantee a defect-free lot. Apply separate safety controls. |
