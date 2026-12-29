---
name: hardware-electronics-and-engineering
description: "Guides physical engineering, electronics, PCB/schematic review, embedded systems, IoT, robotics, CAD/mechanical tolerances, BOM sourcing, power/thermal budgets, and lab bring-up safety. Use when designing, reviewing, calculating, sourcing, or debugging hardware and physical engineering systems."
---

# Hardware, Electronics, IoT, and Physical Engineering

Applies rigorous engineering discipline and physical safety gates to electronics, embedded firmware, mechatronics, CAD/fabrication, and shop/lab workflows. Pair with rules [`04-security-privacy-and-safety`](../../rules/04-security-privacy-and-safety.md), [`10-engineering-software-and-hardware`](../../rules/10-engineering-software-and-hardware.md), and exact thermal/MOSFET/I2C/MLCC/IPC equations in [`references/electrical-thermal-and-ipc-standards.md`](references/electrical-thermal-and-ipc-standards.md).

## 1. Safety & Hazard Gate (Always First)

Before proposing any wiring, power-up, chemical, thermal, laser/RF, or mechanical test:
- Flag **lethal or destructive hazards** prominently at the top: Mains AC (`110–240V+`), high-capacity Li-ion/LiPo cells (short-circuit/thermal runaway), inductive kickback, high-pressure pneumatics, moving actuators, toxic fumes (flux/resin/solvents), or RF/optical exposure.
- Specify required isolation (isolated bench supply, GFCI/RCD, optocouplers/relays, flyback diodes, current-limiting fuses, emergency stop interlocks, PPE). Never advise bypassing safety interlocks.

## 2. Requirements, Budgets & Datasheet Verification

1. **System Budgets Table**: Quantify every physical budget upfront before selecting components:
   - **Power Budget**: Rail voltages, quiescent/average/peak currents per subsystem, regulator efficiency, battery capacity `(Wh)` with `>= 25%` derating margin.
   - **Thermal Budget**: Power dissipation `P_diss` vs package `R_thetaJA`, ambient max temperature `T_amb`, heatsink/airflow needs (`T_junction = T_amb + P_diss * R_thetaJA` well below max rating).
   - **Interface & Logic Matrix**: Voltage domains (`1.8V`, `3.3V`, `5V`, `12V`, `24V`), level shifters, `I2C` pull-ups + address collisions, `SPI` modes, `UART` baud/flow control, `ADC` reference scaling, `ESD` protection.
   - **Mechanical Envelope**: Dimensions (`mm`), mounting holes, connector clearance, IP ingress rating, 3D-print/CNC tolerances (`+0.15` to `+0.30 mm` typical FDM clearance fit; verify per machine).
2. **Datasheet Truth Rule**: Never guess pin numbers, register addresses, or absolute maximum ratings from memory. Verify against the exact part suffix datasheet (e.g., `ADS1115IDGSR` vs generic family) or mark **Unverified — confirm against manufacturer datasheet before wiring/layout**.

## 3. Schematic, PCB, CAD & BOM Review Checklist

- **Power & Protection**: Reverse-polarity protection, inrush/overcurrent protection, TVS diodes on external ports, `100 nF` ceramic decoupling placed tight to every IC `VCC/GND` pin pair plus bulk capacitance, clean ground return plane (avoid splitting high-speed return paths).
- **DFM / DFT (Manufacturability & Testability)**: Accessible labeled test points (`GND` clip loop, rails, buses, reset/boot pins), SWD/JTAG/UART debug header, clear pin-1 and polarity silkscreen visible *after* assembly.
- **BOM Hygiene**: Exact Manufacturer Part Numbers (MPN), package footprints, voltage/tolerance/dielectric specs (e.g., `X7R/C0G` vs `Y5V` ceramics), lifecycle status (active, not NRND/EOL), and pin-compatible alternates.

## 4. Board Bring-Up & Hardware Debugging Protocol

1. **Unpowered checks**: Visual inspection under magnification; multimeter continuity check confirming zero `VCC-to-GND` shorts and expected rail resistances.
2. **Current-limited first power-on**: Set bench PSU voltage and conservative current limit (`I_limit`) before connecting load; verify each rail voltage and ripple on oscilloscope; check thermal hotspots.
3. **Half-split debugging**: Isolate faults stage by stage (`Power -> Clock/Reset -> Bus Comms -> Sensor/Actuator -> Firmware Logic`). Validate actuator firmware fail-safes with loads disconnected first.

- **Practitioner Trap & Fix (`Case 17`)**: Bench prototypes reset randomly in warm enclosures because tiny `0402` Class-II MLCCs lose `50–80%` capacitance under DC bias and LDOs hit thermal shutdown—derate MLCC voltage `>= 2x`, check $T_J$ at max ambient, and drill `#60` in [`docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md`](../../../docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md).

## 5. Verification Checklist

- [ ] Units (`V/mV`, `A/mA`, `W`, `mm/mil`, `degC`) and math double-checked across all equations
- [ ] Every pinout/register claim backed by datasheet reference or explicitly flagged unverified
- [ ] Safety hazards, derating margins (`>= 20–50%`), and current-limited bring-up steps included
