# TLS handshake performance notes

**Status:** Planned. The [TLS testbed](../pqc-testbeds/hybrid-tls-demo.md) verifies negotiation. A separate benchmark would measure handshake latency under controlled conditions.

## Measurement plan

1. Compare full TLS 1.3 handshakes using `X25519` and `X25519MLKEM768`. Keep the certificate, cipher suite, client, server, and network path fixed. Disable session resumption for the comparison.
2. Measure elapsed time around the handshake itself. Exclude process startup, certificate generation, and HTTP response time.
3. Record the OpenSSL version, CPU and operating system, warm-up and sample counts, and any failed handshakes. Alternate the two groups to reduce order effects.
4. Save raw samples and report median and p95 latency for each group.

This experiment compares the performance of two public protocol configurations. Measuring those latencies provides no direct evidence about secret-dependent timing.
