#!/usr/bin/env bash
# setup_workdir.sh <base> : create the work dir the tools expect
set -euo pipefail
BASE=$(realpath -m "$1")
mkdir -p "$BASE"/{packs,raw,bin,cache,tmp}
echo "workdir ready: $BASE"
