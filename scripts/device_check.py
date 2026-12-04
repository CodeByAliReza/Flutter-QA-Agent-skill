"""Basic Android device preflight for the Flutter Autonomous QA skill."""
import json
import shutil
import subprocess
from datetime import datetime, timezone
from pathlib import Path


def run(args):
    try:
        p = subprocess.run(args, capture_output=True, text=True, timeout=20)
        return {"returncode": p.returncode, "stdout": p.stdout.strip(), "stderr": p.stderr.strip()}
    except Exception as exc:
        return {"returncode": -1, "stdout": "", "stderr": str(exc)}


def main():
    adb = shutil.which("adb")
    result = {
        "checked_at": datetime.now(timezone.utc).isoformat(),
        "adb_available": bool(adb),
        "devices": [],
        "notes": []
    }
    if not adb:
        result["notes"].append("ADB not found on PATH. Install Android SDK Platform-Tools.")
    else:
        devices = run(["adb", "devices", "-l"])
        result["adb_devices_raw"] = devices["stdout"]
        lines = devices["stdout"].splitlines()[1:]
        for line in lines:
            if line.strip():
                parts = line.split()
                if len(parts) >= 2:
                    serial, state = parts[0], parts[1]
                    item = {"serial": serial, "state": state}
                    if state == "device":
                        for key, prop in {
                            "model": "ro.product.model",
                            "android_release": "ro.build.version.release",
                            "sdk": "ro.build.version.sdk"
                        }.items():
                            item[key] = run(["adb", "-s", serial, "shell", "getprop", prop])["stdout"]
                        item["screen_size"] = run(["adb", "-s", serial, "shell", "wm", "size"])["stdout"]
                        item["screen_density"] = run(["adb", "-s", serial, "shell", "wm", "density"])["stdout"]
                    result["devices"].append(item)
        if not result["devices"]:
            result["notes"].append("No Android devices detected. Start an emulator or connect a device with USB debugging.")
    out = Path("qa-artifacts")
    out.mkdir(exist_ok=True)
    path = out / "device-preflight.json"
    path.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps(result, indent=2))
    print(f"\nSaved: {path.resolve()}")


if __name__ == "__main__":
    main()
