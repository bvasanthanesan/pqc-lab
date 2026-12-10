#!/usr/bin/env python3
"""Compare two TLS 1.3 key establishment groups with one RSA certificate."""

import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path


GROUPS = ("X25519", "X25519MLKEM768")
TIMEOUT = 10


def wait_for_endpoint(server, log_path):
    deadline = time.monotonic() + TIMEOUT
    while time.monotonic() < deadline:
        output = log_path.read_text(errors="replace")
        match = re.search(r"^ACCEPT (127\.0\.0\.1:\d+)$", output, re.MULTILINE)
        if match:
            return match.group(1)
        if server.poll() is not None:
            break
        time.sleep(0.05)
    raise RuntimeError(f"OpenSSL server did not start on loopback.\n{output}")


def compare_group(endpoint, certificate, group):
    result = subprocess.run(
        [
            "openssl", "s_client", "-connect", endpoint, "-tls1_3",
            "-groups", group, "-servername", "localhost",
            "-verify_hostname", "localhost", "-verify_return_error",
            "-CAfile", str(certificate), "-brief", "-ign_eof",
        ],
        input="GET / HTTP/1.0\r\n\r\n",
        capture_output=True,
        text=True,
        timeout=TIMEOUT,
    )
    details = dict(
        line.split(": ", 1) for line in result.stderr.splitlines() if ": " in line
    )
    expected = {
        "Protocol version": "TLSv1.3",
        "Verification": "OK",
    }
    matches = all(
        details.get(label, "").casefold() == value.casefold()
        for label, value in expected.items()
    )
    negotiated_group = details.get("Negotiated TLS1.3 group", "")
    if not negotiated_group:
        # Some OpenSSL builds report classical groups under "Peer Temp Key".
        negotiated_group = details.get("Peer Temp Key", "").split(",", 1)[0]
    signature = details.get("Signature type", "")
    if (
        result.returncode
        or not matches
        or negotiated_group.casefold() != group.casefold()
        or not signature.lower().startswith("rsa")
        or not result.stdout.startswith("HTTP/1.0 200 ")
    ):
        raise RuntimeError(f"{group} handshake check failed.\n{result.stderr}")

    print(f"{group}: {details['Protocol version']}, "
          f"group={negotiated_group}, "
          f"signature={signature}, verification=OK, HTTP=200")


def main():
    version = subprocess.check_output(["openssl", "version"], text=True, timeout=TIMEOUT)
    print(version.strip(), flush=True)
    with tempfile.TemporaryDirectory(prefix="pqc-tls-") as directory:
        certificate = Path(directory) / "localhost.pem"
        key = Path(directory) / "localhost-key.pem"
        log_path = Path(directory) / "server.log"
        result = subprocess.run(
            [
                "openssl", "req", "-x509", "-newkey", "rsa:2048", "-noenc",
                "-keyout", str(key), "-out", str(certificate), "-days", "1",
                "-subj", "/CN=localhost", "-addext", "subjectAltName=DNS:localhost",
            ],
            capture_output=True,
            text=True,
            timeout=TIMEOUT,
        )
        if result.returncode:
            raise RuntimeError(f"Could not generate the lab certificate.\n{result.stderr}")

        with log_path.open("w") as log, subprocess.Popen(
            [
                "openssl", "s_server", "-accept", "127.0.0.1:0",
                "-cert", str(certificate), "-key", str(key), "-tls1_3",
                "-groups", ":".join(GROUPS), "-www",
            ],
            stdin=subprocess.DEVNULL,
            stdout=log,
            stderr=subprocess.STDOUT,
        ) as server:
            try:
                endpoint = wait_for_endpoint(server, log_path)
                for group in GROUPS:
                    compare_group(endpoint, certificate, group)
            finally:
                if server.poll() is None:
                    server.terminate()
                    try:
                        server.wait(timeout=2)
                    except subprocess.TimeoutExpired:
                        server.kill()


if __name__ == "__main__":
    try:
        main()
    except (OSError, RuntimeError, subprocess.SubprocessError) as error:
        sys.exit(f"Lab failed: {error}")
