#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"
export PATH="/Library/TeX/texbin:$PATH"

pandoc twilight-imperium-4-pok-quickstart-ru.md \
  -o twilight-imperium-4-pok-quickstart-ru.pdf \
  --pdf-engine=xelatex

echo "Created twilight-imperium-4-pok-quickstart-ru.pdf"
