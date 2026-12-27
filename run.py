"""Run the lightweight checks, one named verification program or every replay."""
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
    "estimates": "check_estimates.py",
}
EXTENDED = {
    "early": "check_early.py",
    "twenty-one": "check_twenty_one.py",
    "parity": "check_parity.py",
    "uniform": "check_uniform.py",
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", choices=["check", "all", *CHECKS, *EXTENDED],
                        nargs="?", default="check")
    target = parser.parse_args().target
    for name, script in (CHECKS | EXTENDED).items():
        if target in ("all", name) or (target == "check" and name in CHECKS):
            if target == "all":
                print(f"Running {name}", flush=True)
            subprocess.run([sys.executable, str(ROOT / "scripts" / script)], cwd=ROOT, check=True)


if __name__ == "__main__":
    main()
