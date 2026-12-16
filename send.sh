set -euo pipefail
first=$(ls send/*.json | head -1)
jq --arg sha "$HEAD_SHA" '.head_sha = $sha' "$first" > first.json
id=$(gh api "repos/$GITHUB_REPOSITORY/check-runs" --input first.json --jq .id)
for file in $(ls send/*.json | tail -n +2); do
  gh api --method PATCH "repos/$GITHUB_REPOSITORY/check-runs/$id" --input "$file" > /dev/null
done
