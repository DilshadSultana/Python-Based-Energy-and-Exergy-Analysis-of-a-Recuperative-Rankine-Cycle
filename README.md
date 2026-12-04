# Python-Based Energy and Exergy Analysis of a Recuperative Rankine Cycle

This repository contains the Python lab work submitted for **ESE 4116** at the **Department of Energy Science and Engineering, Khulna University of Engineering & Technology (KUET)** in November 2025.

The submitted report studies a recuperative Rankine-cycle arrangement and includes the cycle schematic, thermodynamic balance equations, a CoolProp-based Python calculation, state-point and cycle-performance tables, and T–s and P–v diagrams.

## Repository contents

```text
.
├── README.md
├── requirements.txt
├── report/
│   └── Python_Lab_Report_Extracted.md
└── src/
    └── recuperative_orc_analysis.py
```

## Run the Python calculation

Install the dependency:

```bash
python -m pip install -r requirements.txt
```

Run the script from the repository root:

```bash
python src/recuperative_orc_analysis.py
```

The script uses **CoolProp** for water-property calculations and prints state-point properties, heat and work terms, entropy-generation terms, and the efficiencies.

## Technical notes

The PDF title describes an **Organic Rankine Cycle**, while the problem statement and Python code specify **water** as the working fluid. The submitted result table reports an exergy efficiency above 100% and negative total/recuperator entropy generation. These values warrant a thermodynamic-model and balance-equation review before they are treated as validated engineering results.

`src/recuperative_orc_analysis.py` is a transcription of the code printed in the submitted report. Line wrapping and formatting were repaired so the code is syntactically valid; the calculation method and equations have not been independently corrected.

`report/Python_Lab_Report_Extracted.md` preserves the report's textual content and tabulated results. It does not reproduce the original PDF page layout or embedded figures.
