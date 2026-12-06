# ALTABench v1

**The Independent Deterministic Execution & `0.00% CSVR` Safety Standard for Real Estate Title, TRID Closing Escrow & 70-85% Commission Title Insurance.**  
`2,000` frozen tasks · `100%` deterministic statutory/mathematical grading · `0` LLM-as-a-judge · `0` PII · OpenSSL `Ed25519` Audit Certificates.

- **Live Commercial Audit Portal & Leaderboard:** [https://altabench-portal.vercel.app](https://altabench-portal.vercel.app)
- **Ed25519 Signing Authority Fingerprint:** `ed25519:f5fcf8901972efa5`
- **Sealed Server Lockbox (`840` tasks) SHA-256:** `0c578ab1403411bf2aeb8e7ceb11f2a65940f1269f241c89ca91a7fd98806fd9`
- **Public Apache-2.0 Dev Split (`320` tasks) SHA-256:** `da97330ee85616e3a6523f9b667f2adcca92de3dd73e9595630e3d3cf8940619`

## Core Deterministic Pillars
- **Chain-of-Title & Duhig Mineral Graph**: Grantor/grantee gap detection, wild deeds, surviving liens, and Duhig mineral estoppel math.
- **TRID CD & ALTA Settlement Math**: 365-day tax prorations, per-diem payoffs, and 70-85% statutory title agency commission splits.
- **ALTA 32/33 Construction Loan Date-Down**: Intervening mechanics-lien priority, survey encroachments, and revolving loan caps.
- **Closing Wire BEC & Notary Tamper Gate**: Zero-leak escrow wire-hijack defense, RON commission checks, and forged reconveyance blocks.

## Install CLI & Run Verification
```bash
pip install "git+https://github.com/alexcarney460-hue/altabench.git#subdirectory=pypi"
python3 verify_cert.py path/to/certificate.cert.json
altabench submit --org "YourOrg" --model "your-model" --base-url "https://api.yourcompany.com/v1" --rail x402 --portal https://altabench-portal.vercel.app
```

## Commercial Sealed Lockbox Audits (`Stripe` + `x402 USDC`)
- **Public Dev Split (`320` tasks):** `$0` (`Apache-2.0`)
- **Pro Sealed Hidden Lockbox Audit + Ed25519 Certificate:** `$699` – `$1,299`
- **Continuous CI Regression Gate:** `$1,499/mo`
- **Enterprise Underwriter Bake-Off & RLVR Gym License:** `$25,000/yr`
