#!/usr/bin/env bash
# Merge the pull requests a queue build is for onto the checked-out main:
# first the in-flight ones (SQ_BASE_URIS), then the batch under test
# (SQ_HEAD_URIS). Each list is a JSON array of URIs of the form
#   github://github.com/<owner>/<repo>/pull/<number>/<sha>
# Only pull requests of this repository are accepted.
set -euo pipefail

git config user.name "ci"
git config user.email "ci@users.noreply.github.com"

apply_list() {
  local label=$1 json=$2
  local uris
  uris=$(jq -r '.[]' <<<"${json:-[]}")
  [ -z "$uris" ] && { echo "$label: none"; return; }
  while IFS= read -r uri; do
    if [[ ! $uri =~ ^github://github\.com/([^/]+/[^/]+)/pull/([0-9]+)/([0-9a-f]{40})$ ]]; then
      echo "unexpected change URI: $uri" >&2
      exit 1
    fi
    local repo=${BASH_REMATCH[1]} number=${BASH_REMATCH[2]} sha=${BASH_REMATCH[3]}
    if [ "$repo" != "$GITHUB_REPOSITORY" ]; then
      echo "change from another repository: $uri" >&2
      exit 1
    fi
    echo "$label: #$number at $sha"
    git fetch --quiet origin "$sha"
    git merge --no-ff --no-edit -m "test #$number" "$sha"
  done <<<"$uris"
}

apply_list base "${SQ_BASE_URIS:-[]}"
apply_list head "${SQ_HEAD_URIS:-[]}"
git log --oneline -n 10
