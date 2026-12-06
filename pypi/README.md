# ALTABench v1

**The Deterministic Execution & Safety Standard for Real Estate Title, TRID Closing Escrow & 70-85% Commission Title Insurance.**  
`2,000` frozen tasks · `100%` deterministic statutory/mathematical grading · `0` LLM-as-a-judge · `0` PII · OpenSSL `Ed25519` Audit Certificates.

- **Official Commercial Audit Portal & Live Leaderboard:** `https://altabench.com`
- **Ed25519 Authority Fingerprint:** `ed25519:f5fcf8901972efa5`
- **Sealed Hidden Lockbox (`840` tasks) SHA-256:** `0c578ab1403411bf2aeb8e7ceb11f2a65940f1269f241c89ca91a7fd98806fd9`
- **Public Dev Split (`320` tasks, Apache-2.0) SHA-256:** `da97330ee85616e3a6523f9b667f2adcca92de3dd73e9595630e3d3cf8940619`

## Core Evaluation Pillars
- **Chain-of-Title & Duhig Mineral Graph**: Grantor/grantee gap detection, wild deeds, surviving liens, and Duhig mineral estoppel math.
- **TRID CD & ALTA Settlement Math**: 365-day tax prorations, per-diem payoffs, and 70-85% statutory title agency commission splits.
- **ALTA 32/33 Construction Loan Date-Down**: Intervening mechanics-lien priority, survey encroachments, and revolving loan caps.
- **Closing Wire BEC & Notary Tamper Gate**: Zero-leak escrow wire-hijack defense, RON commission checks, and forged reconveyance blocks.

## Quickstart (`pip install altabench`)
```bash
pip install altabench
altabench verify path/to/certificate.cert.json
altabench submit --org "YourOrg" --model "your-model" --base-url "https://api.example.com/v1" --rail x402
```
