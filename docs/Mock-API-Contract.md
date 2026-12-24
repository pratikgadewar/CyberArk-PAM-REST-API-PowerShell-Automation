# Local mock API contract

This is the custom simulator's contract, NOT the CyberArk REST API.

**Base:** http://127.0.0.1:8765 (or an explicitly configured local port)

| Method | Route | Function |
| --- | --- | --- |
| GET | /health | Check demo identity and availability |
| GET | /demo/safes | List fictional Safe metadata |
| POST | /demo/safes | Register approved fictional Safe metadata |
| GET | /demo/accounts | List fictional account metadata |
| POST | /demo/accounts | Register approved fictional account metadata |

## Safe request example

```json
{"name":"DEMO-EXAMPLE","owner":"DemoOps","approval":"APPROVED"}
```

## Account request example

```json
{"accountName":"demo-example","target":"target.example.invalid","safe":"DEMO-EXAMPLE","platform":"Linux","approval":"APPROVED"}
```

Allowed platform labels: Windows, Linux, Database. They are demo values, not vendor platform IDs. Approval is a synthetic workflow flag, not a security control. A previously registered fictional Safe is required. No passwords, key material, credential values or arbitrary extra fields are accepted.

## Response meaning

| HTTP status | Meaning |
| --- | --- |
| 200 | Read success or identical existing record (unchanged) |
| 201 | Fictional metadata record created |
| 400 | Invalid synthetic metadata, JSON or field |
| 403 | Demo approval flag not approved |
| 404 | Unknown route |
| 409 | Missing Safe or duplicate key with conflicting metadata |

Data is stored in memory and resets when the server stops. This toy server intentionally omits pagination, authentication, TLS, persistence, real authorization and audit controls. Do not deploy it as a real service.
