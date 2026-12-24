# Verified demo test results

**Environment:** Python 3.12.16, isolated loopback mock API.  
**Outcome:** Seven HTTP integration tests passed and the standalone CSV-to-API demo finished with the expected totals. No live CyberArk connection was made. PowerShell process execution remains pending.

## Integration tests

| Test | Result |
| --- | --- |
| Health and seeded data | Pass |
| Safe creation, unchanged duplicate and conflict | Pass |
| Pending approval rejected | Pass |
| Missing Safe rejected | Pass |
| Account creation, unchanged duplicate and conflict | Pass |
| Non-fictional target and unknown credential field rejected | Pass |
| Unknown route | Pass |

## Fresh CSV demo

| Outcome | Count |
| --- | --- |
| Approved Safe metadata created | 3 |
| Pending Safe rejected | 1 |
| Approved account metadata created | 3 |
| Pending account rejected | 1 |
| Missing Safe rejected | 1 |
| Final Safe metadata total (includes seed) | 4 |
| Final account metadata total (includes seed) | 4 |

The outputs below were recorded by running the Python sample in the local preparation environment, not hand-written production logs.

See [integration-test-output.txt](integration-test-output.txt) and [sample-demo-output.txt](sample-demo-output.txt). Rerun tests locally to produce your own evidence.
