#!/usr/bin/env python3
"""Verify a Script Extender .package against Norbyte's updater public key (ECDSA P-256 / SHA-256).
Usage: python verify_package_signature.py path/to/v60.0.0.0-<digest>.package   (needs: pip install cryptography)
The package = zip bytes + 164-byte trailer: 4-byte magic 'NSE1' (little-endian), 64-byte r||s (big-endian), 96 bytes unused."""
import sys, hashlib
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives.asymmetric.utils import encode_dss_signature
from cryptography.hazmat.primitives import hashes
from cryptography.exceptions import InvalidSignature
PUB = bytes.fromhex("6e6c8f5432165365f107563dd8bd41dcb5e62bf339e430fd9bb70d6cbfd43ac1974440ea12c86d8de09c219a09dbfc2d31d05d67cdad2d995b7b2d27f5c78b2c")
d = open(sys.argv[1], "rb").read(); T = 164; t = d[-T:]
assert t[:4] == b"1ESN", "no NSE1 trailer"
k = ec.EllipticCurvePublicKey.from_encoded_point(ec.SECP256R1(), b"\x04" + PUB)
try:
    k.verify(encode_dss_signature(int.from_bytes(t[4:36], "big"), int.from_bytes(t[36:68], "big")), d[:-T], ec.ECDSA(hashes.SHA256()))
    print("SIGNATURE VALID; package sha256 =", hashlib.sha256(d).hexdigest())
except InvalidSignature:
    print("SIGNATURE INVALID"); sys.exit(1)
