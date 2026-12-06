# TernaryShield-V2 PQC Benchmarks

Reproducible benchmark harness comparing **TernaryShield-V2** (Zero-Multiplier Post-Quantum Cryptography) against **NIST-standardized PQC** (`ML-KEM-768` / `ML-DSA-65` via `liboqs`).

## Architecture (Zero-Exposure Evaluation)
- **Local NIST Baseline:** Runs `ML-KEM-768` and `ML-DSA-65` locally on your CPU using `liboqs-python`.
- **Remote TernaryShield-V2 Endpoint:** Calls `https://pqc.polygonal.in/api/bench/run` to execute TernaryShield-V2 in-memory on our reference server, returning pure server-side CPU compute time (excluding network latency), key/ciphertext sizes, and round-trip verification.

> **Enterprise & University Evaluation:** To benchmark compiled `.so` binaries locally on your own hardware, request an evaluation license under NDA at `https://polygonal.in`.

## Quick Start
```bash
pip install -r requirements.txt
python3 bench_pqc.py --iterations 1000
python3 verify_vectors.py
```
