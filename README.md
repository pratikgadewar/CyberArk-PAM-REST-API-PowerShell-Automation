# PAM REST API & PowerShell Automation Toolkit

### CyberArk-oriented reference workflows · Local mock API · Metadata automation

**Author:** Pratik Gadewar  
**Role:** CyberArk PAM Consultant / IAM Engineer  
**Experience:** 8+ years in PAM and IAM

![Scope](https://img.shields.io/badge/Scope-Fictional%20Offline%20Demo-245A75)
![Automation](https://img.shields.io/badge/Automation-PowerShell-245DA0)
![API](https://img.shields.io/badge/API-Local%20REST%20Mock-188076)
![Tests](https://img.shields.io/badge/Mock%20API%20Tests-7%20Passed-16825D)

## Project overview

An independent automation portfolio demonstrating API-oriented Safe metadata registration, privileged-account onboarding readiness, duplicate handling, approval checks and inventory reporting. It reflects the operational and PowerShell automation focus of my professional experience.

**Important:** The API is a fictional, local-only simulator written using Python's standard library. It does not connect to CyberArk, manage real accounts, retrieve credentials, or implement the vendor's actual REST API. The sample PowerShell clients use its demonstration endpoints. The Python HTTP integration tests were run successfully; the PowerShell clients still require local PowerShell execution.

## Automation architecture

![Offline PAM metadata automation workflow](assets/automation-workflow.png)

## Automation modules

| Module | Function | File |
| --- | --- | --- |
| Safe metadata | Dry-run review and optional local mock creation | [New-DemoSafes.ps1](powershell/New-DemoSafes.ps1) |
| Account metadata | Validate fictional onboarding proposals and register approved metadata | [Submit-DemoOnboarding.ps1](powershell/Submit-DemoOnboarding.ps1) |
| Inventory reporting | Read local mock data and export a summary/report | [Export-DemoPamReport.ps1](powershell/Export-DemoPamReport.ps1) |
| Shared REST helper | Loopback-only REST calls and demo identity check | [Common.psm1](powershell/Common.psm1) |
| Mock API | In-memory synthetic metadata and request validation | [server.py](mock-api/server.py) |

## API contract and verification

The mock API validates fictional labels, explicit approval, existing Safe references and duplicate account-target pairs. Exact duplicate requests return unchanged; conflicting metadata returns a conflict. No credential fields are accepted.

- [Local API contract](docs/Mock-API-Contract.md)
- [Mac / Windows demo guide](docs/Run-the-Demo.md)
- [Integration tests](tests/test_mock_api.py)
- [Automated Python demonstration](tests/run_demo.py)
- [Observed test results](docs/Verified-Test-Results.md)
- [Production integration considerations](docs/Production-Design-Considerations.md)
- [Synthetic Safe inventory](sample-data/safes.csv)
- [Synthetic account inventory](sample-data/accounts.csv)

## Verified mock API results

| Verification | Result |
| --- | --- |
| HTTP integration tests | 7 passed |
| Fresh mock data flow | 4 Safe records and 4 account records (includes one seeded record each) |
| Non-approved proposals | Rejected by mock API |
| Missing Safe | Rejected by mock API |
| Identical duplicate | Idempotent unchanged result |
| PowerShell clients | Prepared; runtime verification pending |

## Quick start

From the project root, run the Python auto-demo and tests (Python 3.10 or newer):

```bash
python3 tests/run_demo.py
python3 -m unittest discover -s tests -p 'test_*.py' -v
```

For executing the PowerShell examples, start the local mock and follow [Run the Demo](docs/Run-the-Demo.md).

## Related portfolio work

- [End-to-End CyberArk PAM Enterprise Lab](https://github.com/pratikgadewar/CyberArk-PAM-End-to-End-Enterprise-Lab)
- [CyberArk PAM Troubleshooting & RCA Handbook](https://github.com/pratikgadewar/CyberArk-PAM-Troubleshooting-RCA-Handbook)

## Security and scope

All account names, Safe labels and target labels are invented. The server binds only to 127.0.0.1 and keeps data in memory; stopping clears the demo. It deliberately has no authentication because it is a local toy simulator containing no real credentials. Do not expose it to a network or point scripts at a real PAM deployment. Any real integration requires current official vendor documentation, authorized access, approved authentication/authorization, encrypted transport, protected logging, testing and change controls.
