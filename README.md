# PAM REST API & PowerShell Automation Toolkit

### CyberArk-oriented reference workflows · Local mock API · Metadata automation

**Author:** Pratik Gadewar  
**Role:** CyberArk PAM Consultant / IAM Engineer  
**Experience:** 8+ years in PAM and IAM

![Scope](https://img.shields.io/badge/Scope-Fictional%20Offline%20Demo-245A75)
![Automation](https://img.shields.io/badge/Automation-PowerShell-245DA0)
![API](https://img.shields.io/badge/API-Local%20REST%20Mock-188076)
![Tests](https://img.shields.io/badge/Mock%20API%20Tests-7%20Passed-16825D)
![PowerShell](https://img.shields.io/badge/PowerShell-Runtime%20Verified-16825D)

## Project Overview

An independent automation portfolio demonstrating API-oriented Safe metadata registration, privileged-account onboarding readiness, duplicate handling, approval checks and inventory reporting. It reflects the operational and PowerShell automation focus of my professional experience.

All 7 Python HTTP integration tests passed, and PowerShell automation workflows were successfully executed on macOS using the local mock API.

**Important:** The API is a fictional, local-only simulator written using Python's standard library. It does not connect to CyberArk, manage real accounts, retrieve credentials, or implement the vendor's actual REST API.

## Automation Architecture

![Offline PAM metadata automation workflow](assets/automation-workflow.png)

## Automation Modules

| Module | Function | File |
| --- | --- | --- |
| Safe metadata | Dry-run review and local mock creation | [New-DemoSafes.ps1](powershell/New-DemoSafes.ps1) |
| Account metadata | Validate onboarding proposals and register approved metadata | [Submit-DemoOnboarding.ps1](powershell/Submit-DemoOnboarding.ps1) |
| Inventory reporting | Read mock data and export inventory reports | [Export-DemoPamReport.ps1](powershell/Export-DemoPamReport.ps1) |
| Shared REST helper | Loopback-only REST calls and demo identity check | [Common.psm1](powershell/Common.psm1) |
| Mock API | In-memory synthetic metadata and request validation | [server.py](mock-api/server.py) |

## Verified Automation Results

**Execution date:** 25 December 2026  
**Environment:** macOS, PowerShell and Python Local Mock REST API

| Verification | Result | Status |
| --- | --- | --- |
| Python HTTP integration tests | 7/7 passed | PASS |
| PowerShell runtime execution | Successfully verified on macOS | PASS |
| Safe creation dry run | Successfully executed | PASS |
| Account onboarding dry run | Successfully executed | PASS |
| Approved Safe creation | 3 new demo Safes created | PASS |
| Approved account onboarding | 3 new demo accounts created | PASS |
| Pending approval validation | Unapproved proposals skipped | PASS |
| Missing Safe validation | Expected error | PASS |
| Duplicate handling | Idempotent unchanged result in API tests | PASS |
| Inventory reporting | 4 Safes and 4 accounts, including seeded records | PASS |

## Account Inventory Distribution

| Platform | Account Count |
| --- | ---: |
| Windows | 1 |
| Linux | 2 |
| Database | 1 |
| Total | 4 |

## Actual Execution Evidence

- [Generated Safe Inventory Report](docs/evidence/demo-safes.csv)
- [Generated Account Inventory Report](docs/evidence/demo-accounts.csv)
- [Verified Test Results](docs/Verified-Test-Results.md)
- [Python Integration Test Output](docs/integration-test-output.txt)
- [Python Demo Output](docs/sample-demo-output.txt)

CSV report generation completed successfully despite non-fatal PowerShell NoTypeInformation deprecation warnings.

## API Contract and Validation

The mock API validates fictional labels, explicit approval, existing Safe references and duplicate account-target pairs. Exact duplicate requests return unchanged; conflicting metadata returns a conflict. No credential fields are accepted.

- [Local API Contract](docs/Mock-API-Contract.md)
- [Mac / Windows Demo Guide](docs/Run-the-Demo.md)
- [Integration Tests](tests/test_mock_api.py)
- [Automated Python Demonstration](tests/run_demo.py)
- [Production Integration Considerations](docs/Production-Design-Considerations.md)
- [Synthetic Safe Inventory](sample-data/safes.csv)
- [Synthetic Account Inventory](sample-data/accounts.csv)

## Quick Start

From the project root, run the Python demonstration and integration tests using Python 3.10 or newer:

```bash
python3 tests/run_demo.py
python3 -m unittest discover -s tests -p 'test_*.py' -v
```

For the PowerShell automation examples, start the local mock API and follow the [Run the Demo Guide](docs/Run-the-Demo.md).

## Technical Skills Demonstrated

- Privileged Access Management automation concepts
- PowerShell scripting
- REST API integration workflows
- Safe metadata management
- Privileged account onboarding validation
- Approval-based workflow validation
- Duplicate handling and error management
- CSV inventory reporting
- Automated integration testing
- Secure automation design considerations

## Related Portfolio Projects

- [End-to-End CyberArk PAM Enterprise Lab](https://github.com/pratikgadewar/CyberArk-PAM-End-to-End-Enterprise-Lab)
- [CyberArk PAM Troubleshooting & RCA Handbook](https://github.com/pratikgadewar/CyberArk-PAM-Troubleshooting-RCA-Handbook)

## Security and Scope

All account names, Safe labels and target labels are invented. The server binds only to 127.0.0.1 and keeps data in memory; stopping clears the demo.

The simulator deliberately has no authentication because it is a local educational environment containing no real credentials.

Do not expose it to a network or point scripts at a real PAM deployment. Production integration requires official vendor documentation, authorized access, approved authentication and authorization, encrypted transport, protected logging, testing and change controls.

This is an independent technical portfolio project. No production or customer information is included.
