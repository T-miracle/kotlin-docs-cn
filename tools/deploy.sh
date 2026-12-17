#!/usr/bin/env bash
set -euo pipefail
umask 077
keys=$(mktemp -d)
trap 'rm -f "$keys/id" "$keys/hosts"; rmdir "$keys"' EXIT
printf '%s\n' "${PRIVATE_KEY:?}" | tr -d '\r' > "$keys/id"
printf 'kotlin-production %s\n' "${SSH_HOST_KEY:?}" > "$keys/hosts"
unset PRIVATE_KEY
cd build
files=(webHelpKR2.zip webHelpImages.zip webHelpMPD2.zip)
sha256sum "${files[@]}" > SHA256SUMS
# Use a single authenticated connection. Stage outside the web root.
printf '%s' "${TARGET:?}" > site-root
tar -cf - "${files[@]}" SHA256SUMS site-root |
  ssh -o BatchMode=yes -o IdentitiesOnly=yes -o StrictHostKeyChecking=yes \
      -o HostKeyAlias=kotlin-production -o UserKnownHostsFile="$keys/hosts" \
      -o ServerAliveInterval=20 -i "$keys/id" -p "${PORT:?}" "${SSH_USER:?}@${HOST:?}" '
    set -eu
    tmp=$(mktemp -d)
    trap '\''rm -f "$tmp/webHelpKR2.zip" "$tmp/webHelpImages.zip" "$tmp/webHelpMPD2.zip" "$tmp/SHA256SUMS" "$tmp/site-root"; rmdir "$tmp"'\'' EXIT
    cd "$tmp"
    tar -xf -
    sha256sum -c SHA256SUMS
    root=$(cat site-root)
    test -d "$root" && test "$root" != / || exit 1
    umask 022
    mkdir -p "$root/images" "$root/multiplatform"
    unzip -oq webHelpImages.zip -d "$root/images"
    unzip -oq webHelpMPD2.zip -d "$root/multiplatform"
    unzip -oq webHelpKR2.zip -d "$root"
    test -s "$root/home.html"
    test -s "$root/multiplatform/get-started.html"
    grep -q kotlin_docs_cn "$root/config.json"
    grep -q kotlin_multiplatform_cn "$root/multiplatform/config.json"
  '
