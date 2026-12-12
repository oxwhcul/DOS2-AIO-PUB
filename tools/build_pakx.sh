#!/usr/bin/env bash
# build_pakx.sh <base> <cache_dir> : build the pak wrapper (LSLib based) -> <base>/bin/pak
set -euo pipefail
BASE=$(realpath -m "$1"); CACHE=$(realpath -m "$2"); REPO=$(cd "$(dirname "$0")/.." && pwd)
dotnet build "$REPO/tools/pakx/pakx.csproj" -c Release -o "$BASE/pakx-bin" -p:LSLibTools="$CACHE/lslib/Packed/Tools" --nologo -v q
cat > "$BASE/bin/pak" <<EOF
#!/usr/bin/env bash
exec dotnet "$BASE/pakx-bin/pakx.dll" "\$@"
EOF
chmod +x "$BASE/bin/pak"
"$BASE/bin/pak" validate "$REPO/tools/pakx" | tail -1
