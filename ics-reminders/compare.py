"""Compare local .ics imports without touching the user's calendars. Python 3.10+, Linux."""
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile

FIXTURES = Path(__file__).resolve().parent / "fixtures"


def inspect_client(root, path):
    env = dict(os.environ, HOME=str(root), XDG_CONFIG_HOME=str(root / "config"),
               XDG_DATA_HOME=str(root / "data"), XDG_CACHE_HOME=str(root / "cache"),
               XDG_STATE_HOME=str(root / "state"), LC_ALL="C.UTF-8", TZ="UTC")
    def run(*args):
        return subprocess.run(args, env=env, cwd=root, check=True, text=True,
                              stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, timeout=30).stdout

    cal = root / "calendar"
    cal.mkdir()
    config = root / "khal.conf"
    config.write_text(f"""[calendars]
[[lab]]
path = {cal}
[locale]
dateformat = %Y-%m-%d
longdateformat = %Y-%m-%d
timeformat = %H:%M
default_timezone = UTC
local_timezone = UTC
[sqlite]
path = {root}/khal.db
""", encoding="utf-8")
    khal = ("khal", "-c", str(config))
    run(*khal, "import", "--batch", "-a", "lab", str(path))
    listing = run(*khal, "list", "--format", "{title}", "2027-01-01", "2033-01-01")
    k_dates = re.findall(r"^.*?(20\d\d-\d\d-\d\d)$", listing, re.M)
    [stored] = cal.glob("*.ics")

    cc = root / "calcurse"
    cc.mkdir()
    calcurse = ("calcurse", "-D", str(cc), "-C", str(cc))
    run(*calcurse, "-i", str(path))
    agenda = run(*calcurse, "-Q", "--from", "01/01/2027", "--to", "12/31/2032")
    c_dates = [f"20{y}-{m}-{d}" for m, d, y in
               re.findall(r"^(\d\d)/(\d\d)/(\d\d):", agenda, re.M)]

    def triggers(content):
        return re.findall(r"^TRIGGER:(.+)$", content, re.M)

    before = triggers(run(*calcurse, "-x"))
    control = {}
    if path.stem == "alarm":
        # Export the very same imported appointment under a different warning setting.
        (cc / "conf").write_text("notification.warning=600\n", encoding="ascii")
        control["exportedWith600"] = triggers(run(*calcurse, "-x"))
    return {
        "khal": {"dates": k_dates, "stored": triggers(stored.read_text(encoding="utf-8"))},
        "calcurse": {"dates": c_dates, "exported": before, **control},
    }


if __name__ == "__main__":
    results = {}
    for name in ("literal", "annual", "alarm"):
        with tempfile.TemporaryDirectory(prefix="birthday-") as temp:
            results[name] = inspect_client(Path(temp), FIXTURES / (name + ".ics"))
    print(json.dumps(results, indent=2))
