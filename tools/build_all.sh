#!/usr/bin/env bash
# build_all.sh : everything after the downloads (public repo): assemble packs -> verify -> README load order check
# env: DOS2_BASE (work dir with raw/ filled), DOS2_PAK (pak wrapper), DOS2_CACHE (fetch_tools.py cache)
set -euo pipefail
T=$(cd "$(dirname "$0")" && pwd); R=$(dirname "$T")
: "${DOS2_BASE:?}" "${DOS2_PAK:?}" "${DOS2_CACHE:?}"
cd "$T"
step() { echo; echo "=== $* ==="; }
step "assemble packs"; python3 build_pub.py
step "verify packs (pins, licences, SHA256SUMS)"; python3 verify_pub.py
step "README load order"; python3 load_order.py readme "$R/README.md" --check
