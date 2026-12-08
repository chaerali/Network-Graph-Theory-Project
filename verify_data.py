"""Verify cleaned parliamentary datasets needed by the network notebooks."""

from pathlib import Path

ROOT = Path(__file__).resolve().parent
expected = []
for chamber in ("camera", "senato"):
    cleaned = ROOT / "Simulation" / "data" / chamber / "cleaned"
    parties = ROOT / "Simulation" / "data" / chamber / "partiti"
    for term in range(14, 20):
        expected.append(cleaned / f"collaborazioni_{term}.csv")
        expected.append(parties / f"partiti_{term}.csv")

missing = [path for path in expected if not path.is_file()]
for path in expected:
    print(("FOUND" if path.is_file() else "MISSING") + ": " + path.relative_to(ROOT).as_posix())

if missing:
    raise SystemExit("Run data_cleaning.ipynb from the Simulation directory to regenerate missing cleaned files.")
