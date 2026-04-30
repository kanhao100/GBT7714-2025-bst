#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd -- "${SCRIPT_DIR}/../.." && pwd)"
BUILD_DIR="${REPO_ROOT}/build/2025"
MAIN="bst-2025-appendix-test"

mkdir -p "${BUILD_DIR}"

export TEXINPUTS="${SCRIPT_DIR}:${REPO_ROOT}:${TEXINPUTS:-}"
export BIBINPUTS="${SCRIPT_DIR}:${REPO_ROOT}:${BIBINPUTS:-}"
export BSTINPUTS="${REPO_ROOT}:${BSTINPUTS:-}"

xelatex -interaction=nonstopmode -halt-on-error -output-directory="${BUILD_DIR}" "${SCRIPT_DIR}/${MAIN}.tex"
(cd "${BUILD_DIR}" && bibtex "${MAIN}")
xelatex -interaction=nonstopmode -halt-on-error -output-directory="${BUILD_DIR}" "${SCRIPT_DIR}/${MAIN}.tex"
xelatex -interaction=nonstopmode -halt-on-error -output-directory="${BUILD_DIR}" "${SCRIPT_DIR}/${MAIN}.tex"
