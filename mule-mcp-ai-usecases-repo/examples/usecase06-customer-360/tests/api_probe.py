import sys
import urllib.error
import urllib.request

BASE = "http://127.0.0.1:8096"
PATHS = ["/api/health", "/api/customers", "/api/customers/C1001",
         "/api/customers/C1001/insights", "/api/customers/UNKNOWN"]

def main():
    passed = 0
    for path in PATHS:
        try:
            with urllib.request.urlopen(BASE + path, timeout=5) as response:
                status = response.status
        except urllib.error.HTTPError as exc:
            status = exc.code
        expected = 404 if path.endswith("/UNKNOWN") else 200
        if status != expected:
            print(f"FAIL {path}: expected {expected}, got {status}")
            return 1
        print(f"PASS {path}: {status}")
        passed += 1
    print(f"{passed}/{len(PATHS)} probes passed")
    return 0

if __name__ == "__main__":
    sys.exit(main())
