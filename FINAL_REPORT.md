# Assignment 3 — Final Integrated Report

## 1. Project objective
The project presents an educational pipeline combining a zero-knowledge-proof-inspired update validation prototype, a 1-out-of-N oblivious-transfer prototype, and a federated-learning simulation. The phases are organized as separate modules so that each protocol can be run and inspected independently.

## 2. Phase A — ZKP prototype

### Method
A numeric update is serialized as little-endian float64 bytes and hashed to a scalar. A commitment is formed using the documented Pedersen-style expression `C = G^m * H^r mod P`. A Schnorr-style proof of knowledge of the opening scalar is generated and verified. A separate direct L2 norm check compares the update norm with a configured bound.

### Tests represented in the phase
- Valid commitment-opening proof.
- Tampered proof rejection.
- Update within the configured norm bound.
- Update outside the configured norm bound.

### Limitation
The group is intentionally tiny and insecure, and the relation between the generators is known. The norm check reads the update directly; it is not a zero-knowledge range proof and does not hide the update from the verifier.

## 3. Phase B — 1-out-of-N Oblivious Transfer

### Method
The sender publishes an RSA public key and random offsets. The receiver chooses one item and forms a request using a private random value and the selected offset. The sender computes candidate roots and derives masks for the messages. The receiver uses its private value to recover the selected plaintext.

### Tests represented in the phase
- Selected item is recovered.
- The request does not explicitly include the selected index.
- A wrong-index decryption attempt does not recover the other item in the demonstration.

### Limitation
This is a semi-honest educational prototype using 512-bit toy RSA. It is not production-secure or malicious-secure. The wrong-index test is illustrative, not a formal proof of OT security.

## 4. Phase C — Federated-learning integration

### Experimental setup
A reproducible synthetic binary-classification dataset with 12 features is split across five label-skewed clients. Logistic regression is trained locally for three epochs per round over 15 federated rounds.

### Compared methods
1. FedAvg.
2. FedAvg with a toy Schnorr-style proof gate and direct L2 update-norm check.
3. FedAvg with the same gate plus an OT-inspired audit-selection demonstration.

### Recorded metrics
Accuracy, precision, recall, F1-score, rejected update count, mean gate-processing time, and comparison plots.

### Recorded test metrics
The prior Phase C execution recorded the following final test scores:

| Method | Accuracy | Precision | Recall | F1 |
|---|---:|---:|---:|---:|
| FedAvg | 0.9646 | 0.9622 | 0.9662 | 0.9642 |
| FedAvg + ZKP gate | 0.9646 | 0.9622 | 0.9662 | 0.9642 |
| FedAvg + ZKP gate + OT-inspired audit selection | 0.9646 | 0.9622 | 0.9662 | 0.9642 |

The saved Phase C output and plots are included in `Phase_C_Federated_Learning/`. Processing-time values are machine-dependent and should not be treated as portable benchmarks.

### Limitation
This is a centralized simulation on synthetic data, not a deployment across independent devices. The ZKP parameters are tiny and insecure, the norm is checked openly rather than with a zero-knowledge range proof, and the OT component is a conceptual audit-selection simulation rather than secure OT. It is not used to aggregate all client updates.

## 5. Overall conclusion
The three phases demonstrate related concepts and a possible educational integration path: update commitment/proof checks, private-choice message transfer, and federated aggregation with validation/audit demonstrations. The supplied code is suitable for classroom exploration and reproducible demonstrations, subject to the limitations above. It does not establish production-grade privacy, integrity, or malicious-party security.

## 6. Reproducibility and submission
Each phase includes a notebook, standalone Python implementation, README, experiment report, and requirements file. Phase C additionally includes its saved plots, JSON results, and test output. Run each phase using the commands in the root README, or upload its notebook to Google Colab and run all cells.
