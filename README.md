# Assignment 3 — Integrated Final Project

## Overview
This repository combines the three assignment phases into one submission:

- **Phase A — ZKP Prototype:** commitment creation, a Schnorr-style proof-of-opening demonstration, proof verification, and a direct update-norm check.
- **Phase B — 1-out-of-N Oblivious Transfer:** an RSA-based educational OT message-flow prototype in which the receiver's selected index is not explicitly included in the request.
- **Phase C — Federated Learning Integration:** a synthetic federated-learning simulation comparing FedAvg, FedAvg with a toy ZKP-style update gate, and FedAvg with the gate plus an OT-inspired audit-selection demonstration.

## Repository structure

```text
Assignment_3_Final_Project/
├── README.md
├── FINAL_REPORT.md
├── .gitignore
├── Phase_A_ZKP/
│   ├── Assignment_3_Phase_A_ZKP.ipynb
│   ├── phase_a_zkp.py
│   ├── README.md
│   ├── experiment_report.md
│   └── requirements.txt
├── Phase_B_Oblivious_Transfer/
│   ├── Assignment_3_Phase_B_OT.ipynb
│   ├── phase_b_oblivious_transfer.py
│   ├── README.md
│   ├── experiment_report.md
│   └── requirements.txt
└── Phase_C_Federated_Learning/
    ├── Assignment_3_Phase_C_FL.ipynb
    ├── phase_c_federated_learning.py
    ├── README.md
    ├── experiment_report.md
    ├── requirements.txt
    ├── phase_c_accuracy.png
    ├── phase_c_metrics_comparison.png
    ├── phase_c_gate_overhead.png
    ├── phase_c_results.json
    └── test_run_output.txt
```

## Requirements
Use Python 3.9 or newer. Install dependencies separately for the phase you want to run:

```bash
python -m pip install -r Phase_A_ZKP/requirements.txt
python -m pip install -r Phase_B_Oblivious_Transfer/requirements.txt
python -m pip install -r Phase_C_Federated_Learning/requirements.txt
```

## Run locally

```bash
python Phase_A_ZKP/phase_a_zkp.py
python Phase_B_Oblivious_Transfer/phase_b_oblivious_transfer.py
python Phase_C_Federated_Learning/phase_c_federated_learning.py
```

Alternatively, upload the corresponding `.ipynb` file to Google Colab and choose **Runtime → Run all**. Phase C creates its plots and JSON results in the working directory.

## Suggested GitHub submission
1. Create a new GitHub repository, for example `assignment-3-integrated-project`.
2. Upload the contents of this folder (not the ZIP file itself, unless your instructor specifically requests an archive).
3. Keep the three phase folders and the root `README.md` and `FINAL_REPORT.md`.
4. Commit with a clear message such as `Submit integrated Assignment 3 project`.
5. Verify that all notebooks, Python files, reports, requirements files, and Phase C output artifacts appear in the repository.

## Important security and research limitations
All three phases are **educational prototypes**, not production cryptography:
- Phase A uses a tiny toy group; the generator relation is known. Its L2 norm check reads the update directly and is not a zero-knowledge range proof.
- Phase B uses 512-bit toy RSA and illustrates a semi-honest flow only. It is not malicious-secure, and its tests are not a formal security proof.
- Phase C uses synthetic data and a centralized simulation. Its ZKP-style gate is insecure and performs an open norm check. The OT component is a conceptual audit-selection simulation, not secure OT and not the mechanism aggregating all client updates.

Do not use these implementations to protect real data or make production-security claims. Use audited cryptographic protocols and modern parameters for real deployments.
