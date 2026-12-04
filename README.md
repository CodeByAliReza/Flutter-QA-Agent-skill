# Flutter Autonomous QA Skill

A reusable skill package for an AI agent that tests Flutter apps on Android emulators and physical Android devices.

## Package contents
- `SKILL.md`: agent role, workflow, safety rules, execution and reporting contract.
- `references/`: test libraries, UI/UX standards and severity guide.
- `scripts/`: ADB preflight, screenshot capture and HTML report utilities.
- `examples/`: sample machine-readable test results.

## Install
Copy the entire `flutter-autonomous-qa` directory into your agent's skills directory. Keep `SKILL.md` and `references/` together, then enable/register the skill using your agent framework.

## Windows prerequisites
- Python 3.10+
- Android Studio / Android SDK Platform-Tools
- Android emulator or USB-debugging-enabled Android device
- Flutter and Dart SDK for white-box source testing
- Optional: Maestro and Patrol

Check ADB:
```powershell
adb version
adb devices -l
```

## Run helper scripts
```powershell
python scripts\device_check.py
python scripts\capture_screenshot.py --name home-screen
Copy-Item examples\results.example.json results.json
python scripts\generate_report.py --input results.json --output report.html
```

For multiple devices, pass `--serial emulator-5554` to the screenshot script.

## Important limitations
This package is a skill specification and starter toolkit, not a complete autonomous testing runtime. The agent still needs an LLM, device-control access and configured automation frameworks. The helper scripts do not discover screens or execute test cases by themselves.

## Recommended implementation stages
1. Validate ADB and capture a screenshot.
2. Install and launch an authorized APK.
3. Discover screens and UI hierarchy.
4. Generate app-specific tests from observed controls and requirements.
5. Execute safe UI flows with Maestro or Patrol.
6. Add Flutter widget/integration tests when source is available.
7. Collect evidence and generate the final report.
