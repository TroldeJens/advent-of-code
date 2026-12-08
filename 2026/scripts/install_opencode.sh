#!/usr/bin/env bash
set -euo pipefail

## ============================================================================
## Install opencode and write a default GitHub Copilot config
##
## Installs the opencode CLI with the official install script and creates
## ~/.config/opencode/opencode.jsonc if it does not exist yet.
##
## Usage:
##   bash scripts/install_opencode.sh
##
## Prerequisites:
##   - curl on PATH
##
## Behaviour:
##   - Never overwrites an existing opencode config.
##   - Does not fix ownership of ~/.local. In the dev container this is done by .devcontainer/post_create_commands.sh.
##   - The GitHub login itself is interactive: run `opencode auth login`.
## ============================================================================

log_info()  { echo "[install-opencode] $*"; }
log_error() { echo "[install-opencode] ERROR: $*" >&2; }

usage() {
  echo "Usage: $0" >&2
}

require_cmd() {
  if ! command -v "$1" >/dev/null 2>&1; then
    log_error "'$1' is not installed or not on PATH."
    exit 1
  fi
}

if [[ $# -gt 0 ]]; then
  log_error "Unexpected argument: $1"
  usage
  exit 2
fi

OPENCODE_CONFIG_DIR="${HOME}/.config/opencode"
OPENCODE_DATA_DIR="${HOME}/.local/share/opencode"

echo
echo "Configuration:"
echo "  OPENCODE_CONFIG_DIR: ${OPENCODE_CONFIG_DIR}"
echo "  OPENCODE_DATA_DIR:   ${OPENCODE_DATA_DIR}"
echo

require_cmd curl

## --- Install ---------------------------------------------------------------
## Install opencode using the official install script.
##   See: https://opencode.ai/docs
log_info "Installing opencode..."
curl -fsSL https://opencode.ai/install | bash

## The installer may not update PATH for this non-interactive shell, so only warn.
if ! command -v opencode >/dev/null 2>&1; then
  log_info "opencode is not on PATH yet. Open a new terminal and run 'command -v opencode'."
fi

## --- Directories -----------------------------------------------------------
## The data directory is a named volume. Its ownership is fixed by
##   .devcontainer/post_create_commands.sh, so only ensure it exists.
if ! mkdir -p "${OPENCODE_DATA_DIR}" 2>/dev/null; then
  log_error "Cannot create ${OPENCODE_DATA_DIR}. Check ownership of ${HOME}/.local."
  log_error "In the dev container, run: sudo chown -R \"\$(id -u):\$(id -g)\" \"\${HOME}/.local\""
  exit 1
fi

## --- Config ----------------------------------------------------------------
## Create a default config using the GitHub Copilot provider.
##   An existing config is never overwritten.
mkdir -p "${OPENCODE_CONFIG_DIR}"
if [[ ! -f "${OPENCODE_CONFIG_DIR}/opencode.jsonc" ]]; then
  log_info "Writing default opencode config..."
  cat > "${OPENCODE_CONFIG_DIR}/opencode.jsonc" <<'EOF'
{
  "$schema": "https://opencode.ai/config.json",
  "enabled_providers": ["github-copilot"],
  "model": "github-copilot/claude-sonnet-5.5",
  "small_model": "github-copilot/claude-haiku-4.5",
  "default_agent": "plan",
  "permission": {
    "edit": "deny",
    "bash": "ask"
  }
}
EOF
else
  log_info "opencode config already exists. Leaving it untouched."
fi

log_info "Done. Open a new terminal, then run 'opencode auth login' and select GitHub Copilot."
