"""Run a single verification program or the complete lightweight check suite."""
import argparse
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
CHECKS = {"map": "check_map.py", "six": "check_six.py"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", choices=["check", *CHECKS], nargs="?", default="check")
    target = parser.parse_args().target
    for name, script in CHECKS.items():
        if target in ("check", name):
            subprocess.run([sys.executable, str(ROOT / "scripts" / script)], cwd=ROOT, check=True)


if __name__ == "__main__":
    main()
