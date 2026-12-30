# Phase C Experiment Report — Federated Learning Integration

## Objective
Compare FedAvg, FedAvg with an educational ZKP-style update gate, and FedAvg with that gate plus an OT-inspired audit-selection demonstration.

## Dataset and setup
A reproducible synthetic binary classification dataset with 12 features is partitioned across five label-skewed clients. Logistic regression is trained locally for three epochs per round and aggregated over 15 rounds.

## Methods
1. FedAvg: sample-count-weighted averaging of client updates.
2. FedAvg + ZKP: toy Schnorr-style proof-of-opening gate plus direct L2 norm threshold check.
3. FedAvg + ZKP + OT: method 2 plus a conceptual private audit-selection interface. OT is not used to aggregate all client updates.

## Metrics
Test Accuracy, Precision, Recall, F1-score, rejected update count, mean gate processing time, and three comparison graphs.

## Results
Run the notebook or Python script and paste the actual metric table here. Attach the generated plots. Do not invent results.

## Limitations
Synthetic data is not a standard benchmark. This is a centralized simulation, not multi-device deployment. The ZKP parameters are tiny and insecure; norm is checked openly, not with a ZK range proof. OT is a conceptual simulation, not secure OT. Timing is machine-dependent.

## Conclusion
The experiment is a reproducible teaching scaffold. Conclusions must be limited to this synthetic simulation; production use requires audited cryptographic protocols and a distributed FL implementation.
