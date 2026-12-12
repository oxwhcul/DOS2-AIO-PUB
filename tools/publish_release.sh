#!/usr/bin/env bash
# publish_release.sh : publish the public pack zips as assets of the rolling release "build-latest" (DOS2-AIO-PUB only).
# Order: delete previous rolling release/tag -> create the new release -> prune any other build releases.
# Uses the gh CLI with GH_TOKEN (GITHUB_TOKEN). Needs "contents: write" on the job.
set -euo pipefail
: "${DOS2_BASE:?}" "${GITHUB_SHA:?}" "${GITHUB_REPOSITORY:?}"
export GH_REPO="$GITHUB_REPOSITORY"
REL="$DOS2_BASE/release"; TAG=build-latest

# safety: this script only publishes from the public MIT-only repo
case "$GH_REPO" in */DOS2-AIO-PUB) ;; *) echo "::error::refusing to publish from $GH_REPO (only DOS2-AIO-PUB)"; exit 1 ;; esac
VIS=$(gh repo view "$GH_REPO" --json visibility --jq .visibility)
[ "$VIS" = "PUBLIC" ] || { echo "::error::repo visibility is $VIS, expected PUBLIC"; exit 1; }

drop_release() {  # $1 = tag
  gh release delete "$1" --yes --cleanup-tag 2>/dev/null || true
  gh api -X DELETE "repos/$GH_REPO/git/refs/tags/$1" >/dev/null 2>&1 || true
}
drop_release "$TAG"

NOTES=$(mktemp)
{
  echo "Latest automatic build of the public DOS2 AIO packs (MIT-licensed content only; licences and credits inside each zip)."
  echo
  echo "- Commit: \`$GITHUB_SHA\`"
  echo "- Built: $(date -u '+%Y-%m-%d %H:%M UTC')"
  echo "- Script Extender: v60.0.0.0 (pinned) | LeaderLib: 1.7.31.17 (pinned)"
  echo
  echo "Packs:"
  for N in AIO_Dependencies AIO_QoL_LaughingLeader; do
    echo "- \`$N.zip\` ($(du -h "$REL/$N.zip" | cut -f1))"
  done
  echo
  echo "\`SHA256SUMS-release.txt\` lists the SHA-256 of each zip. Each pack also has its own SHA256SUMS.txt inside."
  echo "Load order: see LOAD_ORDER.md in each zip or the README. In-game testing is done by hand on a PC."
} > "$NOTES"

gh release create "$TAG" "$REL"/*.zip "$REL/SHA256SUMS-release.txt" \
  --target "$GITHUB_SHA" --title "DOS2 AIO public build (latest)" --notes-file "$NOTES" --latest

for t in $(gh release list --limit 100 --json tagName --jq '.[].tagName'); do
  case "$t" in
    "$TAG") ;;
    build-*) echo "pruning old build release $t"; drop_release "$t" ;;
  esac
done
gh release view "$TAG" --json assets --jq '.assets[] | "\(.name) \(.size)"'
