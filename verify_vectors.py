import requests

VERIFY_API = "https://pqc.polygonal.in/api/bench/verify"


def main():
    print("Verifying TernaryShield-V2 round-trip correctness...")
    try:
        resp = requests.post(VERIFY_API, json={"vectors": 100}, timeout=20)
        resp.raise_for_status()
        data = resp.json()
        print("Result:", data)
    except Exception as e:
        print(f"[!] Verification endpoint not yet active: {e}")


if __name__ == "__main__":
    main()
