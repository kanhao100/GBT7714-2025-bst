#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
OUT_ARG="${1:-_site}"

if [[ "${OUT_ARG}" = /* ]]; then
  OUT="${OUT_ARG}"
else
  OUT="${ROOT}/${OUT_ARG}"
fi

if [[ "${OUT}" = "${ROOT}" || "${OUT}" = "/" ]]; then
  echo "Refusing to build site into ${OUT}" >&2
  exit 1
fi

rm -rf "${OUT}"
mkdir -p "${OUT}"

copy_file() {
  local src="$1"
  local dst="$2"
  mkdir -p "$(dirname -- "${OUT}/${dst}")"
  cp "${ROOT}/${src}" "${OUT}/${dst}"
}

copy_if_exists() {
  local src="$1"
  local dst="$2"
  if [[ -f "${ROOT}/${src}" ]]; then
    copy_file "${src}" "${dst}"
  fi
}

copy_file "site/index.html" "index.html"
copy_file "site/site.css" "site.css"
copy_file "gbt7714-2025.bst" "gbt7714-2025.bst"
copy_file "gbt7714-2015.bst" "gbt7714-2015.bst"
copy_file "README.md" "README.md"
copy_file "LICENSE" "LICENSE"
copy_if_exists ".nojekyll" ".nojekyll"

rsync -a \
  --include='*/' \
  --include='*.md' \
  --include='*.html' \
  --exclude='*' \
  "${ROOT}/docs/" "${OUT}/docs/"

rsync -a \
  --include='*/' \
  --include='*.html' \
  --include='*.py' \
  --include='*.ps1' \
  --include='*.sh' \
  --exclude='*' \
  "${ROOT}/scripts/" "${OUT}/scripts/"

rsync -a \
  --include='*/' \
  --include='*.md' \
  --include='*.tex' \
  --include='*.bib' \
  --include='*.sh' \
  --exclude='*' \
  "${ROOT}/tests/" "${OUT}/tests/"

if [[ -z "${SITE_URL:-}" ]]; then
  for cname in "${ROOT}/CNAME" "${ROOT}/site/CNAME"; do
    if [[ -f "${cname}" ]]; then
      read -r cname_host < "${cname}"
      if [[ -n "${cname_host}" ]]; then
        SITE_URL="https://${cname_host}/"
        break
      fi
    fi
  done
fi

if [[ -z "${SITE_URL:-}" && -n "${GITHUB_REPOSITORY:-}" ]]; then
  owner="${GITHUB_REPOSITORY%%/*}"
  repo="${GITHUB_REPOSITORY#*/}"
  if [[ "${repo}" = "${owner}.github.io" ]]; then
    SITE_URL="https://${owner}.github.io/"
  else
    SITE_URL="https://${owner}.github.io/${repo}/"
  fi
fi

SITE_URL="${SITE_URL:-https://example.com/}"
if [[ "${SITE_URL}" != */ ]]; then
  SITE_URL="${SITE_URL}/"
fi

REPO_URL="${REPO_URL:-}"
if [[ -z "${REPO_URL}" && -n "${GITHUB_REPOSITORY:-}" ]]; then
  REPO_URL="${GITHUB_SERVER_URL:-https://github.com}/${GITHUB_REPOSITORY}"
fi
REPO_URL="${REPO_URL:-https://github.com/}"

escape_sed() {
  printf '%s' "$1" | sed -e 's/[|&]/\\&/g'
}

site_url_escaped="$(escape_sed "${SITE_URL}")"
repo_url_escaped="$(escape_sed "${REPO_URL}")"
sed -i \
  -e "s|__SITE_URL__|${site_url_escaped}|g" \
  -e "s|__REPO_URL__|${repo_url_escaped}|g" \
  "${OUT}/index.html"

lastmod="$(date -u +%F)"
cat > "${OUT}/robots.txt" <<EOF_ROBOTS
User-agent: *
Allow: /

Sitemap: ${SITE_URL}sitemap.xml
EOF_ROBOTS

cat > "${OUT}/sitemap.xml" <<EOF_SITEMAP
<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>${SITE_URL}</loc><lastmod>${lastmod}</lastmod></url>
  <url><loc>${SITE_URL}gbt7714-2025.bst</loc><lastmod>${lastmod}</lastmod></url>
  <url><loc>${SITE_URL}README.md</loc><lastmod>${lastmod}</lastmod></url>
  <url><loc>${SITE_URL}docs/2015-vs-2025.md</loc><lastmod>${lastmod}</lastmod></url>
  <url><loc>${SITE_URL}docs/implementation-notes.md</loc><lastmod>${lastmod}</lastmod></url>
  <url><loc>${SITE_URL}docs/gbt7714-2025-ocr/GBT7714-2025-merged.md</loc><lastmod>${lastmod}</lastmod></url>
  <url><loc>${SITE_URL}tests/2025/bst-2025-appendix-test.tex</loc><lastmod>${lastmod}</lastmod></url>
  <url><loc>${SITE_URL}tests/2025/bst-2025-appendix-test.bib</loc><lastmod>${lastmod}</lastmod></url>
</urlset>
EOF_SITEMAP

echo "Built site at ${OUT}"
echo "SITE_URL=${SITE_URL}"
