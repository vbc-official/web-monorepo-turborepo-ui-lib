#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="016"
SKILL_SLUG="web-monorepo-turborepo-ui-lib"
REPO_URL="https://github.com/vbc-official/web-monorepo-turborepo-ui-lib.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Monorepo Layout" "Existing `pnpm-workspace.yaml`, `turbo.json`, and list of consuming apps and packages."
  printf '  - %s: %s\n' "Build & Styling Strategy" "Whether `packages/ui` compiles to `dist/` (`tsup`/`unbuild`) or transpiles via app bundlers, plus Tailwind/CSS setup."
  printf '  - %s: %s\n' "Peer Dependencies" "Shared framework versions (`react`, `react-dom`, `tailwindcss`) that must remain singletons."
  printf '  - %s: %s\n' "Versioning & CI Needs" "Internal workspace-only (`workspace:*`) vs. npm publishing, plus CI caching expectations."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] `packages/ui` with clean `package.json` `exports`, `peerDependencies`, and `sideEffects`."
  printf '%s\n' "2. [ ] Shared TypeScript config and build pipeline preserving `'use client'` and `.d.ts`."
  printf '%s\n' "3. [ ] Consuming app Tailwind/CSS integration verified."
  printf '%s\n' "4. [ ] Root `turbo.json` pipeline passing `build`, `typecheck`, and `lint` with cache hits."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
