# Python-Based Energy and Exergy Analysis of a Recuperative Rankine Cycle

This repository contains Python laboratory coursework completed for **ESE 4116** at the Department of Energy Science and Engineering, Khulna University of Engineering & Technology (KUET), November 2025.

The submitted report studies a **recuperative Rankine-cycle arrangement using water as the working fluid**. The report's title refers to an Organic Rankine Cycle (ORC), but the problem statement and the CoolProp calculation use water. The repository therefore uses the neutral term *recuperative Rankine cycle* and does not classify this calculation as an ORC model.

## Contents

- `src/recuperative_orc_analysis.py` — formatted transcription of the Python code printed in the submitted report.
- `report/Python_Lab_Report_Extracted.md` — text and tabulated results extracted from the submitted report.
- `requirements.txt` — Python dependency.

The extracted report does not reproduce the original PDF layout or embedded figures.

## Run the calculation

From the repository root:

```bash
python -m pip install -r requirements.txt
python src/recuperative_orc_analysis.py
```

The script uses CoolProp for water-property calculations and prints state-point properties, heat and work terms, entropy-generation terms, and cycle efficiencies.

## Technical status and limitations

The submitted result table reports an exergy efficiency above 100% and negative total and recuperator entropy generation. These are thermodynamic consistency warnings. The numerical results are preserved as submitted; they have **not** been silently corrected or presented as validated performance.

The script is a transcription of the code printed in the submitted report. Formatting and line wrapping were repaired so that the file is syntactically valid, but the equations and calculation method have not been independently corrected. A proper technical revision would require checking the state-point definitions, mass and energy balances, property calls, and entropy-generation calculations against the original assignment and report.

## Academic context

This is an undergraduate laboratory/coursework project, not an independently validated research model. The repository is retained as a record of the calculation and its current technical limitations.
