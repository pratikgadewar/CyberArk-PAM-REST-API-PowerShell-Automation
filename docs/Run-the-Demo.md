# Run the offline automation demo

## Requirements

- Python 3.10+ (standard library only)
- Optional: PowerShell 7+ for running the PowerShell examples
- No CyberArk installation, access token, real account, or external API required

Open Terminal in this repository folder. On Windows, use your available Python command (e.g. `python` instead of `python3`).

## Option A — verified Python demonstration

```bash
python3 tests/run_demo.py
python3 -m unittest discover -s tests -p 'test_*.py' -v
```

These programs start and stop their own local mock server on an available loopback port. They do not contact a real PAM service.

## Option B — PowerShell examples

Terminal 1: start the local server.

```bash
python3 mock-api/server.py
```

Terminal 2, with PowerShell 7 installed, first review proposals (dry run, no API write):

```bash
pwsh -NoProfile -File ./powershell/New-DemoSafes.ps1
pwsh -NoProfile -File ./powershell/Submit-DemoOnboarding.ps1
```

Then, only for the local mock, register the fictional records and generate reports:

```bash
pwsh -NoProfile -File ./powershell/New-DemoSafes.ps1 -Apply
pwsh -NoProfile -File ./powershell/Submit-DemoOnboarding.ps1 -Apply
pwsh -NoProfile -File ./powershell/Export-DemoPamReport.ps1
```

Expected data after a fresh server start and successful execution: four Safe records and four account records, including one seeded record in each collection. The pending rows are skipped by the PowerShell samples. The account with a missing Safe is expected to show an Error; no record is created. The read-only report writes two CSV files under `output/`.

The PowerShell automation workflows were successfully
executed on macOS on 25 December 2026 using the local
mock REST API. All expected inventory totals were
observed, and both CSV reports were generated.

See [Verified Test Results](Verified-Test-Results.md)
and [Execution Evidence](evidence/) for details.
The independent Python demo verified the corresponding HTTP workflow.

Stop the server with Ctrl+C. No data persists. Add your own screenshots only after actual execution, displaying only the fictional demo data.
