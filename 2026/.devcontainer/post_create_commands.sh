#!/usr/bin/env bash
set -euo pipefail

## ============================================================================
## Post-create setup for the dev container
##
## Installs the Python requirements and optionally installs the opencode CLI.
##
## Usage:
##   bash .devcontainer/post_create_commands.sh
##
## Environment:
##   INSTALL_OPENCODE   Set to "true" to run scripts/install_opencode.sh.
##                        (default: unset)
##                        Typically set in .devcontainer/devcontainer.env.
##
## Prerequisites:
##   - pip3 and sudo on PATH
##
## Behaviour:
##   - The opencode installation is delegated to scripts/install_opencode.sh.
## ============================================================================

echo "🐍 Setting up Advent of Code 2026 environment..."

log_info()  { echo "[post-create] $*"; }
log_error() { echo "[post-create] ERROR: $*" >&2; }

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

INSTALL_OPENCODE="${INSTALL_OPENCODE:-false}"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"

echo
echo "Configuration:"
echo "  INSTALL_OPENCODE: ${INSTALL_OPENCODE}"
echo "  REPO_ROOT:        ${REPO_ROOT}"
echo

## --- Home directory ownership ----------------------------------------------
## The opencode volume mount creates /home/vscode/.local as root.
##   Fix ownership so tools can write to ~/.local/state and ~/.local/share.
##   Runs first so that a later failure does not leave the directory root-owned.
require_cmd sudo
log_info "Fixing ownership of ${HOME}/.local..."
sudo chown -R "$(id -u):$(id -g)" "${HOME}/.local"

## --- Python libraries ------------------------------------------------------
## Install the libraries defined in the file "requirements.txt".
require_cmd pip3
log_info "Installing Python requirements..."
python3 -m pip install --upgrade pip ## Before installing, upgrade pip to its latest version.
pip3 install -r "${SCRIPT_DIR}/requirements.txt"

## --- opencode (optional) ---------------------------------------------------
if [[ "${INSTALL_OPENCODE}" == "true" ]]; then
  bash "${REPO_ROOT}/scripts/install_opencode.sh"
else
  log_info "INSTALL_OPENCODE is not 'true'. Skipping opencode."
fi

log_info "Done."


echo "✅ Setup complete! Ready to solve AoC challenges."
