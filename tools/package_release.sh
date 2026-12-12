#!/usr/bin/env bash
# package_release.sh : zip each finished pack -> _dos2/release/<Pack>.zip, plus SHA256SUMS-release.txt
set -euo pipefail
: "${DOS2_BASE:?}"
P="$DOS2_BASE/packs"; OUT="$DOS2_BASE/release"
rm -rf "$OUT"; mkdir -p "$OUT"
cd "$P"
for N in AIO_Dependencies AIO_QoL_LaughingLeader; do
  [ -d "$N" ] || { echo "::error::missing pack $N"; exit 1; }
  python3 - "$P" "$N" "$OUT" <<'PY'
import sys, os, zipfile
P, N, OUT = sys.argv[1:4]
with zipfile.ZipFile(os.path.join(OUT, N + '.zip'), 'w', zipfile.ZIP_DEFLATED, compresslevel=6) as z:
    for root, dirs, files in os.walk(os.path.join(P, N)):
        dirs.sort()
        for f in sorted(files):
            p = os.path.join(root, f); z.write(p, os.path.join(N, os.path.relpath(p, os.path.join(P, N))))
PY
  SZ=$(stat -c %s "$OUT/$N.zip")
  [ "$SZ" -lt 2000000000 ] || { echo "::error::$N.zip is $SZ bytes (GitHub release assets must be under 2 GB)"; exit 1; }
  unzip -tq "$OUT/$N.zip" >/dev/null || { echo "::error::$N.zip failed integrity test"; exit 1; }
  echo "$N.zip  $SZ bytes"
done
(cd "$OUT" && sha256sum ./*.zip > SHA256SUMS-release.txt && cat SHA256SUMS-release.txt)
