# ============================================================
# Assignment 3 - Phase A: Educational ZKP Prototype
# Pedersen-style commitment + Schnorr Sigma proof of opening
# ============================================================
# IMPORTANT:
# This is an EDUCATIONAL toy demonstration, not production crypto.
# The tiny group below is insecure and H = G^3 makes the relation
# between generators publicly known. Do not use it for real security.
#
# Also, the norm check below is performed on the update itself. It is
# NOT a zero-knowledge range proof and does not hide the update from
# the verifier. Phase A is a starting prototype, not a complete
# privacy-preserving proof of a hidden norm bound.

import hashlib
import json
import secrets
import time

import numpy as np

# Toy subgroup parameters: P=23, Q=11, G has order Q.
P = 23
Q = 11
G = 2
H = pow(G, 3, P)  # Educational only; known relation weakens binding.


def random_scalar():
    """Return a nonzero scalar modulo Q."""
    return secrets.randbelow(Q - 1) + 1


def hash_to_scalar(data: bytes) -> int:
    """Hash bytes to a scalar modulo Q."""
    return int.from_bytes(hashlib.sha256(data).digest(), "big") % Q


def update_to_bytes(update) -> bytes:
    """Canonicalize a numeric update as little-endian float64 bytes."""
    arr = np.asarray(update, dtype="<f8")
    if not np.all(np.isfinite(arr)):
        raise ValueError("Update contains NaN or infinity.")
    return arr.tobytes()


def create_commitment(update):
    """
    Create C = G^m * H^r mod P, where m hashes the update bytes.
    Returns commitment and opening values (m, r).
    """
    m = hash_to_scalar(update_to_bytes(update))
    r = random_scalar()
    commitment = (pow(G, m, P) * pow(H, r, P)) % P
    return commitment, m, r


def generate_schnorr_proof(commitment: int, m: int, r: int):
    """
    Prove knowledge of r such that C / G^m = H^r (mod P).

    A = H^k; c = H(commitment, m, A); z = k + c*r (mod Q).
    """
    k = random_scalar()
    A = pow(H, k, P)
    transcript = f"{commitment}:{m}:{A}".encode("utf-8")
    c = hash_to_scalar(transcript)
    z = (k + c * r) % Q
    return {"A": A, "z": z}


def verify_schnorr_proof(commitment: int, m: int, proof: dict) -> bool:
    """Verify H^z = A * (C / G^m)^c (mod P)."""
    try:
        A = int(proof["A"])
        z = int(proof["z"])
    except (KeyError, TypeError, ValueError):
        return False

    if not (1 <= A < P and 0 <= z < Q):
        return False

    transcript = f"{commitment}:{m}:{A}".encode("utf-8")
    c = hash_to_scalar(transcript)

    gm = pow(G, m, P)
    opening_component = (commitment * pow(gm, -1, P)) % P

    left = pow(H, z, P)
    right = (A * pow(opening_component, c, P)) % P
    return left == right


def validate_update_norm(update, max_norm=5.0):
    """Directly check L2 norm; this is NOT a zero-knowledge range proof."""
    arr = np.asarray(update, dtype=float)
    if not np.all(np.isfinite(arr)):
        return False, float("inf")
    norm = float(np.linalg.norm(arr))
    return norm <= max_norm, norm


def run_phase_a():
    print("=" * 65)
    print("ASSIGNMENT 3 - PHASE A: ZKP MODULE")
    print("=" * 65)
    print("\n[1] Toy cryptographic parameters")
    print(f"P={P}, Q={Q}, G={G}, H={H}")
    print("WARNING: parameters are intentionally tiny and insecure.")

    # Reproducible demonstration update
    rng = np.random.default_rng(42)
    client_update = rng.normal(loc=0.0, scale=0.5, size=10)

    print("\n[2] Client update generated")
    print("Number of parameters:", len(client_update))

    commitment, m, r = create_commitment(client_update)
    proof = generate_schnorr_proof(commitment, m, r)

    print("\n[3] Commitment and Schnorr proof generated")
    print("Commitment:", commitment)
    print("Proof A:", proof["A"])
    print("Proof z:", proof["z"])

    print("\n[4] Server-side demonstration checks")
    start = time.perf_counter()
    proof_valid = verify_schnorr_proof(commitment, m, proof)
    norm_valid, update_norm = validate_update_norm(client_update, max_norm=5.0)
    verification_time_ms = (time.perf_counter() - start) * 1000

    print("Schnorr proof valid:", proof_valid)
    print(f"Update L2 norm: {update_norm:.4f}")
    print("Norm within bound:", norm_valid)
    print(f"Verification/check time: {verification_time_ms:.4f} ms")

    print("\n[5] Security test: tampered proof")
    tampered_proof = dict(proof)
    tampered_proof["z"] = (tampered_proof["z"] + 1) % Q
    tampered_rejected = not verify_schnorr_proof(commitment, m, tampered_proof)
    print("Tampered proof rejected:", tampered_rejected)

    print("\n[6] Security test: out-of-bound update")
    malicious_update = np.array([10, 12, 15, 9, 11, 14, 13, 8, 10, 12], dtype=float)
    malicious_valid, malicious_norm = validate_update_norm(malicious_update, max_norm=5.0)
    malicious_rejected = not malicious_valid
    print(f"Malicious update L2 norm: {malicious_norm:.4f}")
    print("Out-of-bound update rejected:", malicious_rejected)

    results = {
        "schnorr_proof_valid": bool(proof_valid),
        "normal_update_within_bound": bool(norm_valid),
        "tampered_proof_rejected": bool(tampered_rejected),
        "out_of_bound_update_rejected": bool(malicious_rejected),
        "verification_and_norm_check_time_ms": round(verification_time_ms, 4),
        "max_update_norm": 5.0,
        "actual_update_norm": round(update_norm, 6),
        "security_note": "Toy group; direct norm check; not a production ZKP range proof."
    }

    all_tests_passed = all([
        proof_valid, norm_valid, tampered_rejected, malicious_rejected
    ])

    print("\n[7] Final results")
    print(json.dumps(results, indent=2))
    print("\nALL TESTS PASSED:", all_tests_passed)
    print("\nPHASE A EXECUTION COMPLETED")

    return results


if __name__ == "__main__":
    run_phase_a()
