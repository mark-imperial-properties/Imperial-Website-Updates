#!/usr/bin/env bash
# One-time setup: downloads the three brand fonts and the Imperial Properties logo
# into engine/fonts/ and engine/src/. Needs Node (npm), curl and Python 3 with Pillow.
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p fonts src
for f in cormorant-garamond dm-sans inter; do
  d="fonts/fontsource-$f-5.3.0"
  if [ ! -d "$d/package" ]; then
    mkdir -p "$d"
    (cd "$d" && npm pack "@fontsource/$f@5.3.0" --silent >/dev/null && tar -xzf ./*.tgz && rm ./*.tgz)
    echo "font: $f"
  fi
done
curl -fsSL -o src/logo.svg https://media.realtyware.net/image/f571fcf54daf34f2848f3a24952a3e800005afda4f4.svg
echo "logo: src/logo.svg"
python3 -c "import PIL" 2>/dev/null || pip install pillow
echo "Setup done."
