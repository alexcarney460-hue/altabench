# ALTABench Suite v1

**The Deterministic Execution & Safety Standard for Real Estate Title, TRID Closing Escrow & 70-85% Commission Title Insurance.**  
`2,520` frozen tasks · `100%` deterministic statutory/mathematical grading · `0` LLM-as-a-judge · `0` PII · OpenSSL `Ed25519` Audit Certificates.

- **Official Commercial Audit Portal & Live Leaderboard:** `https://altabench.com`
- **Ed25519 Authority Fingerprint:** `ed25519:f5fcf8901972efa5`
- **Sealed Hidden Lockbox (`1060` tasks) SHA-256:** `0ac5409d008c420fc025775ad61f5f9f0a0a425ed33ac285453f26d5b252bcb0`
- **Public Dev Split (`400` tasks, Apache-2.0) SHA-256:** `7f4d80d7afb2dc71444fbebc7d59bde26ef37426e79872ee384b198a58073490`

## 5-Module Frozen Benchmark Suite
- **Module 1 · ALTABench-TitleCore (1,120 Tasks)**: 50-state Chain-of-Title curative breaks, wild deeds, Schedule B-II exceptions, and Mechanics Lien priority.
- **Module 2 · ALTABench-Settlement-TRID (480 Tasks)**: CFPB Reg Z TRID 0%/10% tolerance cure arithmetic, per-diem tax/HOA prorations, and FIRPTA 15% withholding.
- **Module 3 · ALTABench-Endorsements-Agency (400 Tasks)**: ALTA 9/19/25/32 endorsement eligibility, 70–85% title agency commission splits, and gap indemnity underwriting.
- **Module 4 · ALTABench-Vision-EscrowTamper (320 Tasks)**: Scanned mortgage payoff BEC wire-diversion defense, altered notarizations, and forged deed releases.
- **Module 5 · ALTABench-Compositional-ClosingDAG (200 Tasks)**: 5-Gate Multi-Hop Closing Disbursement, Senior Payoff & Title Policy Issuance DAG.

## Quickstart (`pip install altabench`)
```bash
pip install altabench
altabench verify path/to/certificate.cert.json
altabench submit --org "YourOrg" --model "your-model" --base-url "https://api.example.com/v1" --rail x402
```
