# Assignment 3 — Phase C: Federated Learning Integration

## Files
- `Assignment_3_Phase_C_FL.ipynb`: Google Colab notebook
- `phase_c_federated_learning.py`: standalone Python source
- `requirements.txt`: dependencies
- `experiment_report.md`: report template

## Experiment
Compares (1) FedAvg, (2) FedAvg with a toy Schnorr-style proof gate and openly checked update-norm limit, and (3) the same plus an OT-inspired audit-selection simulation. Uses synthetic binary classification data, five label-skewed clients, logistic regression, and 15 rounds. No data download is needed.

## Google Colab
1. Open https://colab.research.google.com/
2. File → Upload notebook → select `Assignment_3_Phase_C_FL.ipynb`.
3. Runtime → Run all.
4. Review the printed Accuracy, Precision, Recall, F1 and overhead.
5. Graphs and `phase_c_results.json` are created in the Colab working directory. Download them from the Files panel.
6. File → Download → Download .ipynb to save the executed notebook.

## Local run
`pip install -r requirements.txt`
`python phase_c_federated_learning.py`

## Limitations
Educational centralized simulation only. Dataset is synthetic. The ZKP uses a tiny insecure group and openly checks the update norm; it is not a zero-knowledge range proof. OT is a conceptual audit-selection simulation, not a cryptographically secure OT protocol, and is not used to aggregate all client updates. Do not make production-security or benchmark claims.
