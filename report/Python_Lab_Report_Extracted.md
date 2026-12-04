# Python Lab Report — Text Extraction

**Original report title:** Energetic and exergetic performance analysis of a Recuperative Organic Rankine Cycle by Python  
**Student:** Dilshad Sultana  
**Course:** ESE 4116  
**Department:** Energy Science and Engineering, Khulna University of Engineering & Technology (KUET)  
**Date on report:** November 2025

> This Markdown file preserves the report's textual content and tabulated results. The original report's page layout and embedded diagrams/plots are not reproduced here. The Python listing is stored separately in `src/recuperative_orc_analysis.py`.

## 1. Cycle description

The Recuperative Organic Rankine Cycle (Recuperative-ORC) consists of a pump, evaporator, turbine, internal heat exchanger (recuperator), and condenser arranged in a closed loop. The cycle uses a working fluid as an energy carrier to absorb and transfer heat.

The pump increases the pressure of the working fluid. The recuperator is located between the turbine outlet and pump outlet and recovers part of the turbine exhaust heat to preheat the pressurized liquid before it enters the evaporator. The preheated fluid absorbs external heat in the evaporator and becomes high-temperature, high-pressure vapor. The vapor expands through the turbine and produces mechanical work. The exhaust vapor then transfers some remaining heat in the recuperator before entering the condenser, where it returns to liquid and flows back to the pump.

The submitted report includes a Recuperative-ORC component schematic, a temperature–entropy (T–s) diagram, and a pressure–volume (P–v) diagram.

## 2. Mathematical model

The report presents mass balance (MBE), energy balance (EBE), entropy balance (EnBE), and exergy balance (ExBE) equations for the pump, evaporator, turbine, condenser, and internal heat exchanger.

### Pump

- MBE: `ṁ1 = ṁ2`
- EBE: `ṁ1 h1 + Ẇpump = ṁ2 h2`
- EnBE: `ṁ1 s1 + Ṡgen,pump = ṁ2 s2`
- ExBE: `ṁ1 e1 + Ẇpump = ṁ2 e2 + Ėdest,pump`

### Evaporator

- MBE: `ṁ2a = ṁ3`
- EBE: `ṁ2a h2a + Q̇evap = ṁ3 h3`
- EnBE: `ṁ2a s2a + Q̇evap/Tsource + Ṡgen,evap = ṁ3 s3`
- ExBE: `ṁ2a e2a + Q̇evap(1 − T0/Tsource) = ṁ3 e3 + Ėdest,evap`

### Turbine

- MBE: `ṁ3 = ṁ4`
- EBE: `ṁ3 h3 = ṁ4 h4 + Ẇturb`
- EnBE: `ṁ3 s3 + Ṡgen,turb = ṁ4 s4`
- ExBE: `ṁ3 e3 = ṁ4 e4 + Ẇturb + Ėdest,turb`

### Condenser

- MBE: `ṁ4a = ṁ1`
- EBE: `ṁ4a h4a = ṁ1 h1 + Q̇cond`
- EnBE: `ṁ4a s4a + Ṡgen,cond = ṁ1 s1 + Q̇cond/Tsink`
- ExBE: `ṁ4a e4a = ṁ1 e1 + Q̇cond(1 − T0/Tsink) + Ėdest,cond`

### Internal heat exchanger

- MBE: `ṁ2 + ṁ4 = ṁ2a + ṁ4a`
- EBE: `ṁ2 h2 + ṁ4 h4 = ṁ2a h2a + ṁ4a h4a`
- EnBE: `ṁ2 s2 + ṁ4 s4 + Ṡgen,recup = ṁ2a s2a + ṁ4a s4a`
- ExBE: `ṁ2 e2 + ṁ4 e4 = ṁ2a e2a + ṁ4a e4a + Ėdest,recup`

### Overall system

- Net work: `Ẇnet = Ẇturb − Ẇpump`
- Total entropy generation: sum of pump, recuperator, evaporator, turbine, and condenser entropy-generation rates.
- Total exergy destruction: sum of the corresponding component exergy-destruction rates.
- Thermal efficiency: `ηth = Ẇnet/Q̇evap`
- Exergetic efficiency as printed: `ηex = Ẇnet/[Q̇evap(1 − T0/Tsource)]`

## 3. Problem statement and input data

The problem statement describes a recuperative Rankine cycle using water as the working fluid. The cycle operates between a boiler pressure of 8 MPa and a condenser pressure of 10 kPa. Steam enters the turbine at 480 °C with a mass flow rate of 1.2 kg/s and expands through a turbine with 85% efficiency. Condensate leaves the condenser at 40 °C and is pumped back to the boiler using a pump with 85% efficiency. A recuperator with effectiveness 0.75 preheats the feedwater using heat recovered from the turbine exhaust. Pressure losses and kinetic and potential energy changes are neglected.

| Input | Value |
|---|---:|
| Working fluid specified in problem/code | Water |
| Mass flow rate | 1.2 kg/s |
| Boiler pressure | 8 MPa |
| Condenser pressure | 10 kPa |
| Turbine inlet temperature | 480 °C |
| Condenser outlet temperature | 40 °C |
| Turbine efficiency | 0.85 |
| Pump efficiency | 0.85 |
| Recuperator effectiveness | 0.75 |
| Ambient temperature for exergy calculation | 298.15 K |

## 4. Calculation method

The printed Python program imports `PropsSI` from `CoolProp.CoolProp` and uses it to obtain water enthalpy, entropy, density, temperature, and quality properties. It calculates the pump and turbine processes, recuperator outlet states, heat and work quantities, entropy-generation terms, and thermal/exergy efficiencies.

The faithful code transcription is provided separately at `src/recuperative_orc_analysis.py`. The dependency is listed in `requirements.txt`.

## 5. Results reported in the submitted PDF

### Table 1. State-point properties

| State | P (kPa) | T (°C) | h (kJ/kg) | s (kJ/kg·K) | x |
|---|---:|---:|---:|---:|---:|
| 1 | 10 | 40.000 | 167.535 | 0.5724 | -1.000 |
| 2 | 8000 | 40.579 | 177.009 | 0.5770 | -1.000 |
| 2a | 8000 | 295.008 | 1765.826 | 3.9975 | — |
| 3 | 8000 | 480.000 | 3349.645 | 6.6613 | -1.000 |
| 4 | 10 | 45.806 | 2295.431 | 7.2445 | — |
| 4a | 10 | 45.806 | 706.615 | 2.2632 | — |

### Table 2. Work and heat-transfer values

| Quantity | Value (kW) |
|---|---:|
| Pump work input, Wp | 11.369 |
| Turbine work output, Wt | 1265.057 |
| Net work output, Wnet | 1253.688 |
| Boiler heat input, Qev | 1900.584 |
| Condenser heat rejection, Qcon | 646.895 |
| Recuperator heat transfer, Qrec | 1906.579 |

### Table 3. Overall cycle results

| Quantity | Reported value |
|---|---:|
| Mass flow rate | 1.200 kg/s |
| Thermal efficiency | 65.9633% |
| Exergy efficiency | 109.1874% |
| Total entropy generation | -0.457744 kW/K |
| Pump entropy generation | 0.005491 kW/K |
| Turbine entropy generation | 0.699925 kW/K |
| Evaporator entropy generation | 0.673020 kW/K |
| Condenser entropy generation | 0.036764 kW/K |
| Recuperator entropy generation | -1.872944 kW/K |

## 6. Figures listed in the report

The original PDF contains:
- Figure 1: Temperature–entropy (T–s) diagram.
- Figure 2: Pressure–volume (P–v) diagram.
- A Recuperative-ORC schematic and component/state-point diagram on the earlier pages.

## 7. Notes requiring technical review

The report title calls the system an **Organic Rankine Cycle**, while its problem statement and Python property calls specify **Water** as the working fluid. The output tables also report an exergy efficiency greater than 100% and negative total and recuperator entropy generation. These are the report's printed results and should not be treated as validated performance figures without reviewing the thermodynamic model, state definitions, and balance equations.
