#!/usr/bin/env python3
"""Write analysis_ui_shots/patients.csv, the synthetic table behind the
split-by-patient screenshot in classification.qmd.

Ten patients, each imaged as control and treated cells. Every patient has its own
baseline and its own response to treatment, so a classifier that has seen a
patient's cells scores higher on them than on a new patient's.
"""
from pathlib import Path

import numpy as np
import pandas as pd

# feature: (control mean, treatment shift, patient-baseline SD, patient-response SD, cell SD)
FEATURES = {
    "Lifetime fit_nadh: a1": (70.0, 2.5, 3.0, 1.5, 2.5),
    "Lifetime fit_nadh: tm": (900.0, -50.0, 60.0, 30.0, 50.0),
    "Lifetime fit_fad: a1": (75.0, -2.0, 3.0, 1.5, 3.0),
    "Lifetime fit_fad: tm": (600.0, 35.0, 50.0, 25.0, 45.0),
    "Intensity morphology_nadh: area": (180.0, 8.0, 15.0, 6.0, 30.0),
    "Derived: redox_ratio": (0.80, 0.03, 0.04, 0.02, 0.04),
}
IMAGES_PER_TREATMENT = 3

rng = np.random.default_rng(42)
rows = []
for patient in [f"P{i:02d}" for i in range(1, 11)]:
    baseline = {f: rng.normal(0, p[2]) for f, p in FEATURES.items()}
    response = {f: p[1] + rng.normal(0, p[3]) for f, p in FEATURES.items()}
    for treatment in ("control", "treated"):
        for image in range(1, IMAGES_PER_TREATMENT + 1):
            image_name = f"{patient}_{treatment}_{image}"
            for cell in range(1, rng.integers(25, 56) + 1):
                row = {"cell_id": f"{image_name}_{cell}"}
                for f, (mean, _, _, _, cell_sd) in FEATURES.items():
                    row[f] = mean + baseline[f] + (treatment == "treated") * response[f] + rng.normal(0, cell_sd)
                rows.append(row | {"image_name": image_name, "patient_id": patient, "treatment": treatment})

out = Path(__file__).resolve().parent.parent / "analysis_ui_shots" / "patients.csv"
pd.DataFrame(rows).round(4).to_csv(out, index=False)
print(f"{len(rows)} cells -> {out}")
