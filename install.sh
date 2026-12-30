#!/usr/bin/env bash
# Installs ASkills for every T3 Code provider on this machine.
#
# Copies the skills into the global skill folders read by T3 Code providers and
# adds the default reply style (Simple Dimple + Anti-Yap) to each provider's
# global instructions file. Only its own marked block is touched, so existing
# instructions stay intact.
#
# Usage: ./install.sh [--dry-run] [--uninstall] [--no-skills] [--no-instructions]
# Set ASKILLS_HOME to install into a different home directory.
set -euo pipefail

if [[ ${1:-} == --selection ]]; then
  shift
  interpreter=python3
  if ! python3 --version >/dev/null 2>&1; then interpreter=python; fi
  exec "$interpreter" "$(dirname -- "$0")/selection.py" "$@"
fi

DRY_RUN=0
UNINSTALL=0
NO_SKILLS=0
NO_INSTRUCTIONS=0

usage() {
  cat <<'EOF'
Usage: ./install.sh [options]

  -n, --dry-run          Show what would change without writing anything.
      --uninstall        Remove the installed skills and managed reply-style blocks.
      --no-skills        Skip installing the skills.
      --no-instructions  Skip installing the default reply style.
  -h, --help             Show this help.

Environment:
  ASKILLS_HOME       Override the home directory to install into.
  CLAUDE_CONFIG_DIR  Use this Claude config folder instead of ~/.claude.
EOF
}

for arg in "$@"; do
  case "$arg" in
    -n|--dry-run) DRY_RUN=1 ;;
    --uninstall) UNINSTALL=1 ;;
    --no-skills) NO_SKILLS=1 ;;
    --no-instructions) NO_INSTRUCTIONS=1 ;;
    -h|--help) usage; exit 0 ;;
    *) echo "Unknown option: $arg" >&2; usage >&2; exit 2 ;;
  esac
done

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
SKILLS_SRC="$SCRIPT_DIR/skills"
BLOCK_SRC="$SCRIPT_DIR/defaults/reply-style.md"

HOME_DIR="${ASKILLS_HOME:-$HOME}"
CLAUDE_DIR="${CLAUDE_CONFIG_DIR:-$HOME_DIR/.claude}"

START='<!-- askills:default:start -->'
END='<!-- askills:default:end -->'

if [ "$NO_SKILLS" -eq 0 ] && [ ! -d "$SKILLS_SRC" ]; then
  echo "Skills folder not found: $SKILLS_SRC" >&2
  exit 1
fi
if [ "$UNINSTALL" -eq 0 ] && [ "$NO_INSTRUCTIONS" -eq 0 ] && [ ! -f "$BLOCK_SRC" ]; then
  echo "Default reply style not found: $BLOCK_SRC" >&2
  exit 1
fi

# Global skill folders. ~/.agents/skills is the shared Agent Skills standard
# read by Codex, OpenCode, Copilot, Pi, Kiro, Cursor, and fx. The other folders
# cover Claude Code, older Kiro, and Antigravity.
SKILL_TARGETS=(
  "$HOME_DIR/.agents/skills"
  "$CLAUDE_DIR/skills"
  "$HOME_DIR/.kiro/skills"
  "$HOME_DIR/.gemini/config/skills"
)

# Global instructions files (managed marker block).
INSTRUCTION_FILES=(
  "$HOME_DIR/.codex/AGENTS.md"
  "$CLAUDE_DIR/CLAUDE.md"
  "$HOME_DIR/.config/opencode/AGENTS.md"
  "$HOME_DIR/.copilot/copilot-instructions.md"
  "$HOME_DIR/.pi/agent/AGENTS.md"
  "$HOME_DIR/.kiro/steering/AGENTS.md"
  "$HOME_DIR/.fx/AGENTS.md"
  "$HOME_DIR/.gemini/AGENTS.md"
)

# Cursor rule file: a whole file with .mdc frontmatter.
CURSOR_RULE="$HOME_DIR/.cursor/rules/askills.mdc"

TMP_DIR="$(mktemp -d "${TMPDIR:-/tmp}/askills.XXXXXX")"
trap 'rm -rf "$TMP_DIR"' EXIT

# --- Helpers ----------------------------------------------------------------

# replace_block FILE BLOCKFILE > OUTPUT
# Replaces everything from START through END with BLOCKFILE (markers included).
replace_block() {
  awk -v start="$START" -v end="$END" -v blockfile="$2" '
    $0 == start {
      skip = 1
      while ((getline line < blockfile) > 0) print line
      close(blockfile)
      next
    }
    $0 == end && skip { skip = 0; next }
    !skip { print }
  ' "$1"
}

# strip_block FILE > OUTPUT
# Removes the START and END lines and everything between them.
strip_block() {
  awk -v start="$START" -v end="$END" '
    $0 == start { skip = 1; next }
    $0 == end { skip = 0; next }
    !skip { print }
  ' "$1"
}

# trim_blank_edges < INPUT > OUTPUT
trim_blank_edges() {
  awk '
    { lines[NR] = $0 }
    END {
      first = 1
      while (first <= NR && lines[first] ~ /^[[:space:]]*$/) first++
      last = NR
      while (last >= first && lines[last] ~ /^[[:space:]]*$/) last--
      for (i = first; i <= last; i++) print lines[i]
    }
  '
}

# --- Skills -----------------------------------------------------------------

install_skills() {
  [ "$NO_SKILLS" -eq 0 ] || return 0
  for target in "${SKILL_TARGETS[@]}"; do
    for src in "$SKILLS_SRC"/*/; do
      [ -d "$src" ] || continue
      name="$(basename "$src")"
      dest="$target/$name"
      if [ "$DRY_RUN" -eq 1 ]; then
        if [ "$UNINSTALL" -eq 1 ]; then echo "[dry-run] would remove $dest"
        else echo "[dry-run] would copy $name -> $dest"; fi
        continue
      fi
      if [ "$UNINSTALL" -eq 1 ]; then
        if [ -e "$dest" ]; then
          rm -rf "$dest"
          echo "[removed] $dest"
        fi
      else
        mkdir -p "$target"
        rm -rf "$dest"
        cp -R "$src" "$dest"
        echo "[installed] $dest"
      fi
    done
  done
}

# --- Default reply style ----------------------------------------------------

install_markdown_block() {
  local file="$1"
  local body="$TMP_DIR/body.md"
  local block="$TMP_DIR/block.md"
  local out="$TMP_DIR/out.md"
  cat "$BLOCK_SRC" > "$body"
  if [ -s "$body" ] && [ "$(tail -c 1 "$body" | wc -l)" -eq 0 ]; then
    printf '\n' >> "$body"
  fi
  {
    printf '%s\n' "$START"
    cat "$body"
    printf '%s\n' "$END"
  } > "$block"

  if [ -f "$file" ] && grep -Fqx "$START" "$file"; then
    replace_block "$file" "$block" > "$out"
    if cmp -s "$file" "$out"; then
      echo "[unchanged] $file"
      return 0
    fi
  elif [ -f "$file" ]; then
    # Keep existing content; add a blank line before the block.
    cat "$file" > "$out"
    if [ -s "$file" ] && [ "$(tail -c 1 "$file" | wc -l)" -eq 0 ]; then
      printf '\n' >> "$out"
    fi
    if [ -s "$file" ]; then
      printf '\n' >> "$out"
    fi
    cat "$block" >> "$out"
  else
    cat "$block" > "$out"
  fi

  if [ "$DRY_RUN" -eq 1 ]; then
    if [ -f "$file" ]; then echo "[dry-run] would update $file"; else echo "[dry-run] would create $file"; fi
    return 0
  fi
  mkdir -p "$(dirname "$file")"
  if [ -f "$file" ]; then echo "[updated] $file"; else echo "[created] $file"; fi
  cat "$out" > "$file"
}

uninstall_markdown_block() {
  local file="$1"
  [ -f "$file" ] || return 0
  grep -Fqx "$START" "$file" || return 0
  if [ "$DRY_RUN" -eq 1 ]; then
    echo "[dry-run] would remove ASkills block from $file"
    return 0
  fi
  local out="$TMP_DIR/out.md"
  strip_block "$file" | trim_blank_edges > "$out"
  if [ -s "$out" ]; then
    printf '\n' >> "$out"
    cat "$out" > "$file"
    echo "[updated] $file (block removed)"
  else
    rm -f "$file"
    echo "[removed] $file (empty after removing block)"
  fi
}

cursor_file_text() {
  local body="$TMP_DIR/cursor-body.md"
  cat "$BLOCK_SRC" > "$body"
  if [ -s "$body" ] && [ "$(tail -c 1 "$body" | wc -l)" -eq 0 ]; then
    printf '\n' >> "$body"
  fi
  printf '%s\n' '---'
  printf '%s\n' 'description: ASkills default reply style (Simple Dimple + Anti-Yap)'
  printf '%s\n' 'alwaysApply: true'
  printf '%s\n' '---'
  printf '%s\n' "$START"
  cat "$body"
  printf '%s\n' "$END"
}

install_cursor_file() {
  local file="$CURSOR_RULE"
  local desired="$TMP_DIR/cursor.mdc"
  local existed=0
  [ -f "$file" ] && existed=1
  cursor_file_text > "$desired"
  if [ "$existed" -eq 1 ] && grep -Fqx "$START" "$file" && cmp -s "$file" "$desired"; then
    echo "[unchanged] $file"
    return 0
  fi
  if [ "$DRY_RUN" -eq 1 ]; then
    if [ "$existed" -eq 1 ]; then echo "[dry-run] would update $file"; else echo "[dry-run] would create $file"; fi
    return 0
  fi
  mkdir -p "$(dirname "$file")"
  cat "$desired" > "$file"
  if [ "$existed" -eq 1 ]; then echo "[updated] $file"; else echo "[created] $file"; fi
}

uninstall_cursor_file() {
  local file="$CURSOR_RULE"
  [ -f "$file" ] || return 0
  grep -Fqx "$START" "$file" || return 0
  if [ "$DRY_RUN" -eq 1 ]; then
    echo "[dry-run] would remove $file"
    return 0
  fi
  rm -f "$file"
  echo "[removed] $file"
}

install_instructions() {
  [ "$NO_INSTRUCTIONS" -eq 0 ] || return 0
  if [ "$UNINSTALL" -eq 1 ]; then
    for file in "${INSTRUCTION_FILES[@]}"; do uninstall_markdown_block "$file"; done
    uninstall_cursor_file
  else
    for file in "${INSTRUCTION_FILES[@]}"; do install_markdown_block "$file"; done
    install_cursor_file
  fi
}

install_skills
install_instructions

echo
if [ "$DRY_RUN" -eq 1 ]; then
  echo "Dry run only. Nothing was changed."
elif [ "$UNINSTALL" -eq 1 ]; then
  echo "ASkills removed. Restart agent sessions in T3 Code to pick up the change."
else
  echo 'Done. In T3 Code, run "Restart agent session" from the command palette or start a new thread.'
fi
