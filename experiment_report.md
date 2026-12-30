# Phase A Experiment Report — ZKP Prototype

## Objective
Implement an educational commitment and Schnorr Sigma proof demonstration, then test proof verification and update-norm rejection.

## Method
A numeric client update is serialized as little-endian float64 bytes and hashed to a scalar `m`. A commitment is computed as `C = G^m * H^r mod P`. The client generates a Schnorr-style proof of knowledge of the opening scalar `r`. The verifier checks the Schnorr equation.

A separate direct L2 norm check compares the update norm with a configured maximum of 5.0.

## Tests
1. Valid commitment opening proof.
2. Tampered proof rejection.
3. Normal update within the configured norm bound.
4. Out-of-bound update rejection.

## Results
Run `Assignment_3_Phase_A_ZKP.ipynb` or `phase_a_zkp.py` and paste the actual console output here. Do not invent results.

## Security limitations
This implementation is an educational toy. Its group parameters are tiny and insecure. The relation between `G` and `H` is known. The norm check reads the update directly and is not a zero-knowledge range proof. Therefore, this prototype does not yet prove a hidden norm bound while keeping the update private.

## Conclusion
The prototype demonstrates the basic flow of commitment creation, Schnorr proof generation/verification, and direct norm-bound testing. A secure final implementation requires vetted cryptographic parameters and a proper zero-knowledge range-proof construction.
