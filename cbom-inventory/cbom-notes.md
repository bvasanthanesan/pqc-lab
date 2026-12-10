# Cryptographic bill of materials

A migration inventory records where cryptography is used, what it does, and how the entry was verified. This example uses the [local TLS testbed](../pqc-testbeds/hybrid-tls-demo.md) as the asset. The lab maintainer owns the asset.

| Component | Role | Observed algorithm | Evidence | Migration action |
| --- | --- | --- | --- | --- |
| TLS 1.3 classical run | Key establishment | X25519 | Negotiated group in client output | Keep as the comparison baseline |
| TLS 1.3 hybrid run | Key establishment | X25519 + ML-KEM-768 | `X25519MLKEM768` in client output | Check support across client and server versions |
| Server certificate and handshake | Authentication | RSA-2048 key and RSA-PSS handshake signature | Certificate generation command and client signature output | Evaluate post-quantum certificate authentication separately |

For a broader assessment, capture the system owner, traffic or data protected, confidentiality lifetime, evidence location, and the software or vendor dependency for each entry. Record whether each item was observed, inferred, or remains unknown before assigning migration priority.

See the [readiness assessment template](../consulting-playbooks/pqc-readiness-template.md).
