# PQC Lab

I'm B. Vasanthanesan, a cybersecurity professional with SOC and red team experience. This portfolio explores how organizations can inventory cryptography, test post-quantum key establishment, and use the results to plan a migration.**I’m interested in security engineering roles focused on PKI, TLS, and post-quantum cryptography migration.**

## Run the TLS 1.3 lab

From the repository root, on Linux with Python 3 and OpenSSL 3.5 or newer:

```bash
python3 pqc-testbeds/hybrid-tls.py
```

The script compares a classical `X25519` handshake with a hybrid `X25519MLKEM768` handshake. Both runs verify the same locally generated RSA certificate, check the negotiated group, and retrieve an HTTP response. See the [method and sample output](pqc-testbeds/hybrid-tls-demo.md).

## Project status

| Project | Status | What to review |
| --- | --- | --- |
| [Hybrid TLS testbed](pqc-testbeds/hybrid-tls-demo.md) | Runnable | A local comparison with checked negotiation and certificate authentication |
| [Cryptographic inventory](cbom-inventory/cbom-notes.md) | Worked example | Inventory entries and migration actions for the TLS testbed |
| [PQC readiness assessment](consulting-playbooks/pqc-readiness-template.md) | Template | Inventory, risk assessment, and migration planning prompts |
| [TLS performance notes](side-channel-tests/timing-analysis.md) | Planned experiment | A method for comparing handshake latency |
| [Standards and learning](resources/nist-pqc-links.md) | Reference | Final NIST standards and learning goals |

## Roadmap

1. Document a TLS migration case study that links each inventory entry to evidence, an owner, and a migration decision.
2. Add an interoperability matrix with client and server versions, negotiated groups, and certificate types.
3. Explore post-quantum signatures in a separate PKI lab, followed by an IPsec migration exercise.

Completed training includes *Quantum Computing & Cybersecurity for Security Professionals* (Udemy, September 2026). Additional learning goals are listed in the [resource notes](resources/nist-pqc-links.md).
