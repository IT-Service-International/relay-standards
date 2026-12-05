#!/usr/bin/env bash
# Synchronize the approved public source branch and release tags without force pushes.
set -euo pipefail
cd "$(dirname "$0")/.."
github=https://github.com/IT-Service-International/relay-standards.git
codeberg=https://codeberg.org/n0hup/relay-standards.git
git fetch "$github" main --tags
source_commit=$(git rev-parse FETCH_HEAD)
git push "$codeberg" "$source_commit:refs/heads/main"
# Push only tags reachable from the approved public source branch.
while IFS= read -r tag; do
  [ -n "$tag" ] || continue
  git push "$codeberg" "refs/tags/$tag:refs/tags/$tag"
done < <(git tag --merged "$source_commit")
actual=$(git ls-remote "$codeberg" refs/heads/main | awk '{print $1}')
test "$actual" = "$source_commit"
printf 'Codeberg mirror verified: %s\n' "$actual"
