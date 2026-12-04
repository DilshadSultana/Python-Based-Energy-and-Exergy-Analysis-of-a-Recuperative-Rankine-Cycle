# Python-Based Energy and Exergy Analysis of a Recuperative Rankine Cycle

This repository contains the Python lab work submitted for **ESE 4116** at the **Department of Energy Science and Engineering, Khulna University of Engineering & Technology (KUET)** in November 2025.

The report studies a recuperative Rankine-cycle arrangement and includes the cycle schematic, thermodynamic balance equations, a CoolProp-based Python calculation, state-point and cycle-performance tables, and T–s and P–v diagrams.

## Repository contents

```text
.
├── README.md
├── requirements.txt
├── report/
│   └── Python_Lab_Report.pdf
└── src/
    └── recuperative_orc_analysis.py
```

## Model inputs shown in the report

| Parameter | Value |
|---|---:|
| Working fluid used in the code | Water |
| Mass flow rate | 1.2 kg/s |
| Boiler pressure | 8 MPa |
| Condenser pressure | 10 kPa |
| Turbine inlet temperature | 480 °C |
| Condenser outlet temperature | 40 °C |
| Turbine efficiency | 85% |
| Pump efficiency | 85% |
| Recuperator effectiveness | 0.75 |

## Run the Python calculation

Install the dependency:

```bash
python -m pip install -r requirements.txt
```

Run the script from the repository root:

```bash
python src/recuperative_orc_analysis.py
```

The script uses **CoolProp** for water-property calculations and prints state-point properties, heat and work terms, entropy-generation terms, and the reported efficiencies.

## Notes on the submitted report

The PDF title describes an **Organic Rankine Cycle**, while the problem statement and Python code specify **water** as the working fluid. The submitted results also report an exergy efficiency above 100% and negative total/recuperator entropy generation. These values warrant a thermodynamic-model and balance-equation review before the results are treated as validated engineering results.

`src/recuperative_orc_analysis.py` is a transcription of the code printed in the report. Line wrapping and formatting were repaired so the code is syntactically valid; the calculation method and equations have not been independently corrected.
