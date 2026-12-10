# Classical and hybrid TLS 1.3 on OpenSSL

Compare two TLS 1.3 connections while keeping server authentication fixed. The classical baseline uses X25519. The hybrid run uses `X25519MLKEM768`, which combines X25519 with ML-KEM-768. Both connections authenticate the server using the same RSA certificate.

## Run the lab

Use Linux, Python 3, and OpenSSL 3.5 or later with both TLS groups available. From the repository root:

```bash
openssl version
openssl list -tls1_3 -tls-groups
python3 pqc-testbeds/hybrid-tls.py
```

The script generates a short-lived self-signed certificate for `localhost`, starts a TLS 1.3 server on an OS-assigned loopback port, and connects once per group. Each client offers a single group, verifies the hostname and certificate against the generated trust anchor, and requests a page over TLS. The script exits with an error if the handshake, group, RSA signature, verification, or HTTP response check fails. It stops the server and removes the temporary certificate and private key on exit.

## Sample run

Captured on Linux x86-64 with Python 3.12.16 and OpenSSL 3.5.10:

```text
OpenSSL 3.5.10 1 Dec 2026 (Library: OpenSSL 3.5.10 1 Dec 2026)
X25519: TLSv1.3, group=X25519, signature=rsa_pss_rsae_sha256, verification=OK, HTTP=200
X25519MLKEM768: TLSv1.3, group=X25519MLKEM768, signature=rsa_pss_rsae_sha256, verification=OK, HTTP=200
```

The negotiated group describes key establishment. The signature describes server authentication. The hybrid case still uses classical RSA authentication, so certificate migration is a separate experiment. The local setup measures functional interoperability within one OpenSSL installation.

- [OpenSSL TLS group configuration](https://docs.openssl.org/3.5/man3/SSL_CONF_cmd/)
- [NIST FIPS 203, ML-KEM](https://csrc.nist.gov/pubs/fips/203/final)
