"""Rebuild the public KIPRI calendar study. Python 3.10+, khal 0.14.1, calcurse 4.8.1."""
import csv
import json
from pathlib import Path
import runpy
import subprocess
import tempfile
from zipfile import ZipFile, ZIP_DEFLATED

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
PACKED = (HERE / "compare.py").exists()
SOURCE = HERE if PACKED else ROOT / "docs/dev-community"
OUTPUT = HERE / "rerun" if PACKED else ROOT / "public/research/ics-reminders"
inspect = runpy.run_path(str(SOURCE / "compare.py"))["inspect_client"]
intervals = ["none", "-PT15M", "-PT1H", "-P1D", "-P3D"]
dates = [f"{y}-02-{29 if y in (2028, 2032) else 28}" for y in range(2027, 2033)]


def fixture(trigger):
    text = (SOURCE / "fixtures/alarm.ics").read_text(encoding="utf-8")
    assert text.count("TRIGGER:-P3D") == 1
    if trigger == "none":
        text = text[:text.index("BEGIN:VALARM")] + text[text.index("END:VEVENT"):]
    else:
        text = text.replace("TRIGGER:-P3D", "TRIGGER:" + trigger)
    return text.replace("\n", "\r\n").encode("utf-8")


def main():
    for client, version in [(["khal", "--version"], "0.14.1"), (["calcurse", "-v"], "4.8.1")]:
        assert version in subprocess.check_output(client, text=True, stderr=subprocess.STDOUT)
    results = {}
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        for trigger in intervals:
            case = work / trigger
            case.mkdir()
            # Each input uses the same event UID in a new, empty profile.
            path = case / "alarm.ics"
            path.write_bytes(fixture(trigger))
            obs = inspect(case, path)
            assert obs["khal"]["dates"] == obs["calcurse"]["dates"] == dates
            results[trigger] = obs
    OUTPUT.mkdir(exist_ok=True, parents=True)
    data = OUTPUT / "observations.json"
    data.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
    table = OUTPUT / "results.csv"
    with table.open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["input_trigger", "khal_stored", "calcurse_export", "calcurse_export_warning_600", "dates_both"])
        for key, result in results.items():
            cc = result["calcurse"]
            writer.writerow([key, *(value[0] if value else "none" for value in
                                    (result["khal"]["stored"], cc["exported"], cc["exportedWith600"])),
                             " ".join(dates)])
    if PACKED:
        print("Matches the published observations:", data.read_bytes() == (HERE / data.name).read_bytes())
        return
    with ZipFile(OUTPUT / "replication.zip", "w", ZIP_DEFLATED) as z:
        for path in (Path(__file__), SOURCE / "compare.py", SOURCE / "fixtures/alarm.ics", data, table):
            z.write(path, "fixtures/alarm.ics" if path.suffix == ".ics" else path.name)
        for i, trigger in enumerate(intervals):
            z.writestr(f"inputs/{i}-{trigger.lstrip('-')}.ics", fixture(trigger))
        z.writestr("README.txt", """KIPRI Hub | 2026-12-20 | https://kiprihub.com/en/research/ics-reminders
Linux, Python 3.10+, khal 0.14.1 and calcurse 4.8.1 on PATH.
Run python3 ics-study.py to regenerate the five inputs from fixtures/alarm.ics,
test them in isolated temporary profiles and compare rerun/observations.json.
All inputs share one UID. Use a separate empty calendar for each file.
The experiment inspects dates and file contents only. No alarm delivery tested.

Для повтора запустите python3 ics-study.py с указанными выше версиями программ.
Каждый файл проверяется в новом временном профиле. У событий один UID.
При ручной проверке используйте отдельный пустой календарь для каждого файла.
Сравниваются даты и данные в файлах. Доставка сигналов не проверялась.
""")


if __name__ == "__main__":
    main()
