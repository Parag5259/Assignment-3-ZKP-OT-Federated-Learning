# Assignment 3 — Phase A: Zero-Knowledge Proof Prototype

## Included files
- `Assignment_3_Phase_A_ZKP.ipynb`: Google Colab/Jupyter notebook.
- `phase_a_zkp.py`: standalone Python implementation.
- `requirements.txt`: Python dependencies.
- `experiment_report.md`: short Phase A report template and limitations.

## Run in Google Colab
1. Open https://colab.research.google.com/
2. Choose **File → Upload notebook**.
3. Upload `Assignment_3_Phase_A_ZKP.ipynb`.
4. Choose **Runtime → Run all**.
5. Confirm the output ends with `ALL TESTS PASSED: True`.
6. Use **File → Download → Download .ipynb** to save your notebook.

Alternatively, upload `phase_a_zkp.py` to Colab and run:
```python
!python phase_a_zkp.py
```

## Run locally
```bash
pip install -r requirements.txt
python phase_a_zkp.py
```

## Important security limitations
This is an educational prototype only:
- It uses a tiny toy group (`P=23`, `Q=11`), which is not cryptographically secure.
- The generator relation `H = G^3 mod P` is known, so this is not a secure Pedersen commitment setup.
- The Schnorr proof demonstrates knowledge of the commitment opening scalar for the toy construction.
- The L2 norm check directly accesses the update. It is not a zero-knowledge range proof and does not hide the update.
- Do not describe this prototype as production-secure or as a complete hidden norm-bound proof.

For a final security-grade implementation, use vetted cryptographic libraries, independently generated group parameters with unknown discrete-log relation, and a proper zero-knowledge range-proof protocol.
