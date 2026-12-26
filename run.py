"""Run a single verification program or the complete lightweight check suite."""
import argparse
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
CHECKS = {
    "map": "check_map.py",
    "six": "check_six.py",
    "seven": "check_seven.py",
    "split": "check_split.py",
}
EXTENDED = {
    "early": "check_early.py",
    "twenty-one": "check_twenty_one.py",
    "parity": "check_parity.py",
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", choices=["check", *CHECKS, *EXTENDED], nargs="?", default="check")
    target = parser.parse_args().target
    for name, script in (CHECKS | EXTENDED).items():
        if target == name or (target == "check" and name in CHECKS):
            subprocess.run([sys.executable, str(ROOT / "scripts" / script)], cwd=ROOT, check=True)


if __name__ == "__main__":
    main()
