#!/bin/bash
# usage: fetch_wiki.sh Page1 Page2 ... -> wiki_raw/<Page>.json (FR wiki wikitext, formatversion=2)
cd /mnt/z/creatures-monsters/_lore_interim/wiki_raw
for pg in "$@"; do
  curl -s -A 'Mozilla/5.0' "https://forgottenrealms.fandom.com/api.php?action=parse&page=${pg}&prop=wikitext&format=json&formatversion=2&redirects=1" -o "${pg}.json"
  echo "$pg $(stat -c %s "${pg}.json")"
done
