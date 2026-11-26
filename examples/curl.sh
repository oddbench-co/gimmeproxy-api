#!/usr/bin/env bash
# Fetch a URL through a fresh public proxy; on failure, ask for another proxy.
# usage: curl.sh https://example.com/
set -u
url=${1:?usage: curl.sh <url>}
for attempt in 1 2 3 4 5 6 7 8; do
  proxy=$(curl -s --max-time 10 'https://gimmeproxy.com/api/getProxy?curl=true&protocol=http')
  case $proxy in
    http*) ;;                       # an address
    *) echo "no proxy: $proxy" >&2; sleep 1; continue ;;   # {"error": ...}
  esac
  if curl -sS --connect-timeout 5 -m 30 -x "$proxy" "$url"; then
    exit 0
  fi
  echo "attempt $attempt through $proxy failed" >&2
done
echo "no working proxy" >&2
exit 1
