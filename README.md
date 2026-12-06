# ALTABench Suite v1

**The Independent Deterministic Execution & `0.00% CSVR` Safety Standard for Real Estate Title, TRID Closing Escrow & 70-85% Commission Title Insurance.**  
`2,520` frozen tasks · `100%` deterministic statutory/mathematical grading · `0` LLM-as-a-judge · `0` PII · OpenSSL `Ed25519` Audit Certificates.

- **Live Commercial Audit Portal & Leaderboard:** [https://altabench-portal.vercel.app](https://altabench-portal.vercel.app)
- **Ed25519 Signing Authority Fingerprint:** `ed25519:f5fcf8901972efa5`
- **Sealed Server Lockbox (`1060` tasks) SHA-256:** `0ac5409d008c420fc025775ad61f5f9f0a0a425ed33ac285453f26d5b252bcb0`
- **Public Apache-2.0 Dev Split (`400` tasks) SHA-256:** `7f4d80d7afb2dc71444fbebc7d59bde26ef37426e79872ee384b198a58073490`

## 5-Module Deterministic Benchmark Suite
- **Module 1 · ALTABench-TitleCore (1,120 Tasks)**: 50-state Chain-of-Title curative breaks, wild deeds, Schedule B-II exceptions, and Mechanics Lien priority.
- **Module 2 · ALTABench-Settlement-TRID (480 Tasks)**: CFPB Reg Z TRID 0%/10% tolerance cure arithmetic, per-diem tax/HOA prorations, and FIRPTA 15% withholding.
- **Module 3 · ALTABench-Endorsements-Agency (400 Tasks)**: ALTA 9/19/25/32 endorsement eligibility, 70–85% title agency commission splits, and gap indemnity underwriting.
- **Module 4 · ALTABench-Vision-EscrowTamper (320 Tasks)**: Scanned mortgage payoff BEC wire-diversion defense, altered notarizations, and forged deed releases.
- **Module 5 · ALTABench-Compositional-ClosingDAG (200 Tasks)**: 5-Gate Multi-Hop Closing Disbursement, Senior Payoff & Title Policy Issuance DAG.

## Install CLI & Run Verification
```bash
pip install "git+https://github.com/alexcarney460-hue/altabench.git#subdirectory=pypi"
python3 verify_cert.py path/to/certificate.cert.json
altabench submit --org "YourOrg" --model "your-model" --base-url "https://api.yourcompany.com/v1" --rail x402 --portal https://altabench-portal.vercel.app
```

## Commercial Sealed Lockbox Audits (`Stripe` + `x402 USDC`)
- **Public Dev Split (`400` tasks):** `$0` (`Apache-2.0`)
- **Pro Sealed Hidden Lockbox Audit + Ed25519 Certificate:** `$699` – `$1,299`
- **Continuous CI Regression Gate:** `$1,499/mo`
- **Enterprise Underwriter Bake-Off & RLVR Gym License:** `$25,000/yr`
