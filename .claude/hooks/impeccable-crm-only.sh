#!/usr/bin/env bash
# Run Impeccable's design hook only for the REV Mortgage CRM prototype in rev-pipeline/.
# clipforge is mostly video compositions (graphics/**/comp.html), which are HTML too and would otherwise be
# flagged as web UI. Kyle, 2026-11-30: "I just wanted it to run against the CRM we're building for Rev Mortgage."
#   after an Edit/Write: only when the edited file is under rev-pipeline/
#   on Stop: only when something under rev-pipeline/ has uncommitted changes
#   on SessionStart: always (it only prepares the session)
ROOT="${CLAUDE_PROJECT_DIR:-$(pwd)}"
BIN="$ROOT/.claude/skills/impeccable/scripts/impeccable"
[ -f "$BIN" ] || exit 0
INPUT="$(cat)"
case "$1" in
  edit) printf '%s' "$INPUT" | grep -Eq '"file_path"[[:space:]]*:[[:space:]]*"[^"]*/rev-pipeline/' || exit 0 ;;
  stop) [ -n "$(git -C "$ROOT" status --porcelain -- rev-pipeline 2>/dev/null)" ] || exit 0 ;;
esac
printf '%s' "$INPUT" | "$BIN" hook
