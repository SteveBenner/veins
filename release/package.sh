#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")/.."
if [[ "$#" != 2 || "$1" != /* || "$2" != /* || ! -f "$1" || -L "$1" || -e "$2" || -L "$2" ]]; then
  echo 'usage: bash release/package.sh /absolute/path/to/veins /new/distribution' >&2
  exit 2
fi
umask 077
out="$2"
mkdir -- "$out"
install -Dm755 -- "$1" "$out/bin/veins"
install -Dm755 -- install.sh "$out/install.sh"
install -Dm644 -- install.py VERSION LICENSE THIRD-PARTY.md INSTALL.md "$out/"
for path in docs/*.md specs/cli.yml benchmarks/README.md; do
  install -Dm644 -- "$path" "$out/$path"
done
install -Dm644 -- skills/install-veins/SKILL.md "$out/skills/install-veins/SKILL.md"
cd -- "$out"
sha256sum bin/veins VERSION skills/install-veins/SKILL.md install.sh install.py LICENSE THIRD-PARTY.md INSTALL.md docs/*.md specs/cli.yml benchmarks/README.md > SHA256SUMS
sha256sum --check SHA256SUMS
[[ "$(bin/veins --version)" == "veins $(<VERSION)" ]]
