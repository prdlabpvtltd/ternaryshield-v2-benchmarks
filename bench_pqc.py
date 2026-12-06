import argparse
import time
import requests

BENCH_API = "https://pqc.polygonal.in/api/bench/run"


def bench_local_liboqs(iterations: int):
    try:
        import oqs
    except ImportError:
        print("[!] liboqs-python not installed; skipping local NIST baseline.")
        return None

    results = {}
    with oqs.KeyEncapsulation("ML-KEM-768") as kem:
        t0 = time.perf_counter()
        for _ in range(iterations):
            pk = kem.generate_keypair()
        keygen_ms = (time.perf_counter() - t0) * 1000 / iterations

        t0 = time.perf_counter()
        for _ in range(iterations):
            ct, ss1 = kem.encap_secret(pk)
        encaps_ms = (time.perf_counter() - t0) * 1000 / iterations

        t0 = time.perf_counter()
        for _ in range(iterations):
            ss2 = kem.decap_secret(ct)
        decaps_ms = (time.perf_counter() - t0) * 1000 / iterations
        assert ss1 == ss2

        results["ML-KEM-768"] = {
            "keygen_ms": round(keygen_ms, 4),
            "encaps_ms": round(encaps_ms, 4),
            "decaps_ms": round(decaps_ms, 4),
            "pk_bytes": len(pk),
            "ct_bytes": len(ct),
        }
    return results


def bench_remote_ternaryshield(iterations: int):
    resp = requests.post(BENCH_API, json={"iterations": iterations}, timeout=30)
    resp.raise_for_status()
    return resp.json()


def main():
    parser = argparse.ArgumentParser(description="TernaryShield-V2 vs NIST PQC Benchmark")
    parser.add_argument("--iterations", type=int, default=1000)
    args = parser.parse_args()

    print(f"Running {args.iterations} iterations...\n")
    local_res = bench_local_liboqs(args.iterations)
    if local_res:
        print("=== Local NIST Baseline (liboqs) ===")
        for alg, m in local_res.items():
            print(f"  {alg}: {m}")

    print("\n=== Remote TernaryShield-V2 (Pure CPU Compute) ===")
    try:
        remote_res = bench_remote_ternaryshield(args.iterations)
        print(f"  {remote_res}")
    except Exception as e:
        print(f"  [!] Remote benchmark endpoint not yet active: {e}")


if __name__ == "__main__":
    main()
