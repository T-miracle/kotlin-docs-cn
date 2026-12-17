#!/usr/bin/env bash
set -euo pipefail
umask 077
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
printf '%s\n' "${PRIVATE_KEY:?}" | tr -d '\r' > "$work/id"
printf 'kotlin-production %s\n' "${SSH_HOST_KEY:?}" > "$work/hosts"
unset PRIVATE_KEY
root=${TARGET%/}
[[ "$root" == /* && "$root" != / && "$PORT" =~ ^[0-9]+$ ]] || exit 1
remote="${SSH_USER:?}@${HOST:?}"
ssh_opts=(-o BatchMode=yes -o IdentitiesOnly=yes -o StrictHostKeyChecking=yes
          -o HostKeyAlias=kotlin-production -o UserKnownHostsFile="$work/hosts"
          -o ConnectTimeout=25 -o ServerAliveInterval=20 -i "$work/id" -p "$PORT")
export RSYNC_RSH="ssh ${ssh_opts[*]}"
umask 022
unzip -oq build/webHelpKR2.zip -d "$work/kr"
unzip -oq build/webHelpImages.zip -d "$work/images"
unzip -oq build/webHelpMPD2.zip -d "$work/mpd"
test -s "$work/kr/home.html"
test -s "$work/mpd/get-started.html"
grep -q kotlin_docs_cn "$work/kr/config.json"
grep -q kotlin_multiplatform_cn "$work/mpd/config.json"
# The destination already contains both sites. Create parents before parallel writers start.
printf -v dest '%q' "$root"
ssh "${ssh_opts[@]}" "$remote" "set -e; command -v rsync; cd $dest; mkdir -p images multiplatform/images"

sync_tree() {
  local label=$1 source=$2 target=$3
  shift 3
  echo "[$label] Checking file checksums"
  # Ignore regenerated timestamps. Keep unrelated files, including other sites.
  rsync -rcpz --chmod=D755,F644 --protect-args --timeout=180 --delay-updates \
    --no-inc-recursive --info=progress2,name0 --stats --outbuf=N "$@" \
    "$work/$source/" "$remote:$root/$target" 2>&1 |
    stdbuf -o0 tr '\r' '\n' | tee "$work/$label.log" | sed -u -e '/^$/d' -e "s/^/[$label] /"
  echo "[$label] Complete"
}

pids=()
sync_tree KR-images images images/ & pids+=("$!")
sync_tree MPD-images mpd/images multiplatform/images/ & pids+=("$!")
sync_tree KR kr '' --exclude=/images/ --exclude=/multiplatform/ & pids+=("$!")
sync_tree MPD mpd multiplatform/ --exclude=/images/ & pids+=("$!")
failed=0
for pid in "${pids[@]}"; do
  wait "$pid" || failed=1
done
if (( failed )); then
  echo "::error::File sync failed. Check the labeled rsync logs."
  exit 1
fi
awk '/Number of regular files transferred:/ {gsub(/,/, "", $NF); total += $NF; streams++}
     END {if (streams != 4) exit 1; print "Total files transferred: " total+0}' "$work"/*.log
ssh "${ssh_opts[@]}" "$remote" "set -e; cd $dest
  test -s home.html
  test -s multiplatform/get-started.html
  grep -q kotlin_docs_cn config.json
  grep -q kotlin_multiplatform_cn multiplatform/config.json"
