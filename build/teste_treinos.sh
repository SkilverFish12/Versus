#!/bin/bash
cd /tmp/claude-0/t
mkdir -p out
printf '%s\n' "$@" | xargs -P 5 -I{} sh -c 'timeout 900 node treinog.js p-{} $W $H > out/{}.txt 2>&1'
for k in "$@"; do grep -h RESUMO out/$k.txt; done
