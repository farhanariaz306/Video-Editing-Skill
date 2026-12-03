#!/usr/bin/env bash
# new_project.sh <slug> [WxH]  — start a HyperFrames video project in projects/<slug>/
# Default 1080x1920 (9:16 social). Also writes BRIEF.md and SPEC.md stubs for the studio skill.
set -euo pipefail
SLUG="${1:?usage: new_project.sh <slug> [1080x1920|1920x1080|1080x1080|1080x1350]}"
SIZE="${2:-1080x1920}"; W="${SIZE%x*}"; H="${SIZE#*x}"
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../../.." && pwd)"
HFCLI="$(ls -d /root/.claude/plugins/cache/hyperframes/hyperframes/*/skills/hyperframes/scripts/plugin-cli.mjs 2>/dev/null | sort -V | tail -1 || true)"
[ -n "$HFCLI" ] || { echo "HyperFrames plugin not found — run the environment setup script or: claude plugin install hyperframes@hyperframes --scope project"; exit 1; }
P="$REPO/projects/$SLUG"
[ -e "$P/index.html" ] && { echo "exists: $P"; exit 1; }
mkdir -p "$P"; cd "$P"
node "$HFCLI" init . --skip-skills --skill=hyperframes --example blank --non-interactive >/dev/null
# resize the blank composition to the target canvas
sed -i -E "s/width=1920, height=1080/width=$W, height=$H/; s/data-width=\"1920\"/data-width=\"$W\"/g; s/data-height=\"1080\"/data-height=\"$H\"/g; s/width: 1920px/width: ${W}px/g; s/height: 1080px/height: ${H}px/g" index.html
mkdir -p assets/fonts assets/audio assets/media review
cat > BRIEF.md <<EOF
# Brief — $SLUG
- Request (verbatim):
- Audience / platform:
- Length · format: · $W×$H @ 30
- Style: <styles/<slug> | brand | reference | derived from subject>
- Must include / must avoid:
- Voice · music · captions:
EOF
cp "$REPO/.claude/skills/studio/references/spec-template.md" SPEC.md 2>/dev/null || true
echo "project: $P ($W x $H)"
grep -oE 'data-(width|height)="[0-9]+"' index.html | sort -u | tr '\n' ' '; echo
