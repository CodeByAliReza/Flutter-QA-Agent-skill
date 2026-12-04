"""Capture a screenshot from a connected Android device using ADB."""
import argparse
import shutil
import subprocess
from datetime import datetime
from pathlib import Path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--serial", help="ADB device serial; omit when only one device is connected")
    parser.add_argument("--output", default="qa-artifacts/screenshots")
    parser.add_argument("--name", default="screen")
    args = parser.parse_args()

    if not shutil.which("adb"):
        raise SystemExit("ADB not found. Install Android SDK Platform-Tools and add adb to PATH.")

    command = ["adb"]
    if args.serial:
        command += ["-s", args.serial]
    command += ["shell", "screencap", "-p", "/sdcard/qa-capture.png"]
    subprocess.run(command, check=True)

    pull = ["adb"]
    if args.serial:
        pull += ["-s", args.serial]
    pull += ["pull", "/sdcard/qa-capture.png"]

    out_dir = Path(args.output)
    out_dir.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    destination = out_dir / f"{args.name}-{stamp}.png"
    with destination.open("wb") as f:
        subprocess.run(pull, check=True, stdout=f)
    print(f"Screenshot saved: {destination.resolve()}")


if __name__ == "__main__":
    main()
