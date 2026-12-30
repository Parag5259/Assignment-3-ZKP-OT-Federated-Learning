# Assignment 3 — Phase B: 1-out-of-N Oblivious Transfer

## Files
- `Assignment_3_Phase_B_OT.ipynb`: Google Colab notebook
- `phase_b_oblivious_transfer.py`: standalone Python source
- `requirements.txt`: dependencies
- `experiment_report.md`: report template

## What it demonstrates
The sender has N messages. The receiver selects one index and sends a request containing a single value `v`, not the selected index. The sender returns masked ciphertexts. The receiver uses its private RSA-derived secret to recover the selected item.

## Google Colab steps
1. Open https://colab.research.google.com/
2. Select **File → Upload notebook**.
3. Upload `Assignment_3_Phase_B_OT.ipynb`.
4. Select **Runtime → Run all**.
5. Check the final line: `ALL TESTS PASSED: True`.
6. Save using **File → Download → Download .ipynb**.

## Run locally
No third-party packages are required:
```bash
python phase_b_oblivious_transfer.py
```

## Security limitations
This is a classroom prototype, not production cryptography:
- Uses 512-bit RSA for speed; this is far below modern security requirements.
- Assumes semi-honest parties; it does not protect against malicious deviations.
- The wrong-index test is illustrative, not a formal proof of receiver privacy.
- Sender choice privacy and receiver item privacy are computational claims under protocol assumptions, not established by a print statement.
- Use a vetted, formally reviewed OT protocol and modern parameters for real systems.
