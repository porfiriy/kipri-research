"""Offline verification for the three public KIPRI Research studies."""
import csv
import hashlib
import json
from collections import Counter
from datetime import date
from pathlib import Path
from subprocess import run
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
ICS = ROOT / "ics-reminders"


def verify_checksums():
    lines = (ROOT / "SHA256SUMS").read_text(encoding="utf-8").splitlines()
    for line in lines:
        expected, name = line.split("  ", 1)
        assert hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == expected, name
    print(f"Checksums matched for {len(lines)} files")


def verify_tables():
    counts = {"calendar-400-years/dates.csv": 146097,
              "calendar-400-years/results.csv": 400,
              "shift-patterns/results.csv": 1410,
              "ics-reminders/results.csv": 5}
    package = json.loads((ROOT / "datapackage.json").read_bytes())
    gaps = Counter()
    for resource in package["resources"]:
        name, schema = resource["path"], resource["schema"]
        keys = set()
        fields = schema["fields"]
        with (ROOT / name).open(encoding="utf-8", newline="") as stream:
            reader = csv.DictReader(stream)
            assert reader.fieldnames == [f["name"] for f in fields], name
            for row in reader:
                assert None not in row and all(row.values())
                for field in fields:
                    value = row[field["name"]]
                    if field["type"] == "integer":
                        int(value)
                    if field["type"] == "date":
                        date.fromisoformat(value)
                key = tuple(row[k] for k in schema["primaryKey"])
                assert key not in keys, key
                keys.add(key)
                if "gap_days" in row:
                    gaps[int(row["gap_days"])] += 1
        assert len(keys) == counts.pop(name), name
        print(name, len(keys))
    assert not counts
    assert gaps == {0: 143394, 1: 2000, 2: 400, 3: 303}


def reproduce(folder, script):
    directory = ROOT / folder
    with TemporaryDirectory() as tmp:
        out = Path(tmp)
        run([sys.executable, str(directory / script), tmp], cwd=tmp, check=True)
        for filename in ["results.csv", "results.json"]:
            assert (out / filename).read_bytes() == (directory / filename).read_bytes()
        if folder == "calendar-400-years":
            with ZipFile(out / "replication.zip") as archive:
                assert archive.read("dates.csv") == (directory / "dates.csv").read_bytes()
    print("Reproduced", folder)


def verify_recording():
    data = json.loads((ICS / "observations.json").read_bytes())
    dates = [f"{year}-02-{29 if year in (2028, 2032) else 28}" for year in range(2027, 2033)]
    with (ICS / "results.csv").open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    inputs = sorted((ICS / "inputs").glob("*.ics"))
    for row, fixture in zip(rows, inputs, strict=True):
        trigger = row["input_trigger"]
        lines = fixture.read_text(encoding="utf-8").splitlines()
        actual = [line[8:] for line in lines if line.startswith("TRIGGER:")]
        assert actual == ([] if trigger == "none" else [trigger])
        obs = data[trigger]
        assert dates == obs["khal"]["dates"] == obs["calcurse"]["dates"]
        assert row["dates_both"].split() == dates
        assert obs["khal"]["stored"] == actual
        assert row["khal_stored"] == trigger
        for field, key, value in [("calcurse_export", "exported", "-P300S"),
                                  ("calcurse_export_warning_600", "exportedWith600", "-P600S")]:
            assert obs["calcurse"][key] == ([value] if actual else [])
            assert row[field] == (value if actual else "none")
    print("Validated the five recorded imports without starting calendar clients")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with Python assertions enabled")
    verify_checksums()
    verify_tables()
    reproduce("calendar-400-years", "calendar-study.py")
    reproduce("shift-patterns", "shift-study.py")
    verify_recording()
