#!/usr/bin/env sh
set -eu
cd "$(dirname "$0")"
for d in sleep-en sleep-zh index-card; do
  xelatex -interaction=nonstopmode -halt-on-error "$d.tex"
  xelatex -interaction=nonstopmode -halt-on-error "$d.tex"
done
