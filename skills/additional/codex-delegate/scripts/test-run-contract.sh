#!/bin/bash
set -u

SKILL_DIR=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
RENDERER="$SKILL_DIR/scripts/render-events.mjs"
LAUNCHER="$SKILL_DIR/scripts/launch-run.sh"
TEST_ROOT=$(mktemp -d "${TMPDIR:-/tmp}/codex-delegate-contract.XXXXXX")
CODEX_BIN="$TEST_ROOT/codex-bin"
SETSID_BIN="$TEST_ROOT/setsid-bin"
BASE_PATH="$CODEX_BIN:/usr/bin:/bin:/usr/sbin:/sbin"
CODEX_CALL_LOG="$TEST_ROOT/codex-calls.log"
export CODEX_CALL_LOG
PASS=0

cleanup() {
  rm -rf -- "$TEST_ROOT"
}
trap cleanup EXIT
if [ "${CODEX_DELEGATE_KEEP_FIXTURES:-no}" = yes ]; then
  trap 'printf "fixtures=%s\n" "$TEST_ROOT"' EXIT
fi

fail() {
  printf 'FAIL: %s\n' "$*" >&2
  exit 1
}

pass() {
  PASS=$((PASS + 1))
  printf 'ok %d - %s\n' "$PASS" "$1"
}

wait_for_terminal() {
  local run=$1
  local tries=0
  while ! grep -q '^exit=' "$run/result.txt" 2>/dev/null; do
    tries=$((tries + 1))
    [ "$tries" -lt 200 ] || fail "terminal record timeout: $run"
    sleep 0.05
  done
}

wait_for_provenance() {
  local run=$1
  local tries=0
  while ! grep -q 'pgid=' "$run/result.txt" 2>/dev/null; do
    tries=$((tries + 1))
    [ "$tries" -lt 200 ] || fail "provenance timeout: $run"
    sleep 0.05
  done
}

watch_terminal_or_death() {
  local run=$1
  local tries=0
  local pg
  while :; do
    grep -q '^exit=' "$run/result.txt" 2>/dev/null && return 0
    pg=$(sed -n '1s/.*pgid=\([0-9]*\).*/\1/p' "$run/result.txt" 2>/dev/null)
    [ -n "$pg" ] && ! kill -0 -"$pg" 2>/dev/null && return 0
    tries=$((tries + 1))
    [ "$tries" -lt 200 ] || return 1
    sleep 0.05
  done
}

launch_run() {
  local workspace=$1
  local run=$2
  local mode=$3
  local launch_path=$4
  local model=${5:-}
  local effort=${6:-}
  local fast_requested=${7:-}
  local ignore_user_config=${8:-no}
  local skip_git_repo_check=${9:-no}
  local host_route=${10:-launcher-subagent}
  local host_model=${11:-fixture-host}
  local routing_reason=${12:-default}
  local sandbox=${13:-read-only}
  local network_access=${14:-no}
  local cyber_access_program=${15:-}
  local route_args=()
  [ "$sandbox" = omit ] || route_args+=(--sandbox "$sandbox")
  [ -z "$model" ] || route_args+=(--model "$model")
  [ -z "$effort" ] || route_args+=(--effort "$effort")
  [ -z "$fast_requested" ] || route_args+=(--fast-requested "$fast_requested")
  [ -z "$cyber_access_program" ] ||
    route_args+=(--cyber-access-program "$cyber_access_program")
  local packet="$run.packet.md"
  local manifest="$run.manifest"

  mkdir -p "$workspace" "$(dirname "$run")"
  printf '%s\npayload-token-%s\n' "$mode" "$mode" > "$packet"
  (
    cd "$TEST_ROOT" || exit 1
    PATH=$launch_path
    export PATH
    /bin/bash "$LAUNCHER" --workspace "$workspace" \
      --packet "$packet" --run-dir "$run" ${route_args[@]+"${route_args[@]}"} \
      --network-access "$network_access" \
      --ignore-user-config "$ignore_user_config" \
      --skip-git-repo-check "$skip_git_repo_check" \
      --host-route "$host_route" --host-model "$host_model" \
      --routing-reason "$routing_reason" > "$manifest"
  ) || fail "launcher script failed: $run"
}

status_of() {
  node "$RENDERER" "$1/events.jsonl" --status
}

mkdir -p "$CODEX_BIN" "$SETSID_BIN"
ln -s "$(command -v node)" "$CODEX_BIN/node"
cat > "$CODEX_BIN/codex" <<'EOF'
#!/bin/bash
output=
model=omitted
effort=omitted
service_tier=omitted
cyber_access_program=omitted
network_access=inherited
sandbox=omitted
ignore_user_config=no
skip_git_repo_check=no
printf 'call\n' >> "$CODEX_CALL_LOG"
while [ "$#" -gt 0 ]; do
  case "$1" in
    -o|--output-last-message)
      output=$2
      shift 2
      ;;
    -m|--model)
      model=$2
      shift 2
      ;;
    -c|--config)
      case "$2" in
        model_reasoning_effort=*) effort=${2#*=} ;;
        service_tier=*) service_tier=${2#*=} ;;
        sandbox_workspace_write.network_access=*) network_access=${2#*=} ;;
      esac
      shift 2
      ;;
    --cyber-access-program)
      cyber_access_program=$2
      shift 2
      ;;
    -s|--sandbox)
      sandbox=$2
      shift 2
      ;;
    -C|--cd)
      shift 2
      ;;
    --json|exec)
      shift
      ;;
    --ignore-user-config)
      ignore_user_config=yes
      shift
      ;;
    --skip-git-repo-check)
      skip_git_repo_check=yes
      shift
      ;;
    -)
      shift
      break
      ;;
    *)
      shift
      ;;
  esac
done
printf 'model=%s effort=%s tier=%s ignore_user_config=%s skip_git_repo_check=%s\n' \
  "$model" "$effort" "$service_tier" "$ignore_user_config" \
  "$skip_git_repo_check" >&2
printf 'network_access=%s\n' "$network_access" >&2
printf 'codex_sandbox=%s\n' "$sandbox" >&2
printf 'cyber_access_program=%s\n' "$cyber_access_program" >&2
prompt=$(cat)
mode=${prompt%%$'\n'*}
printf '%s\n' '{"type":"thread.started","thread_id":"mock-thread"}'
case "$mode" in
  SUCCESS)
    printf 'captured:%s\n' "$prompt" > "$output"
    printf '%s\n' '{"type":"item.completed","item":{"id":"a","type":"agent_message","text":"mock complete"}}'
    printf '%s\n' '{"type":"turn.completed","usage":{"input_tokens":1,"output_tokens":1}}'
    exit 0
    ;;
  MISSING)
    printf '%s\n' '{"type":"turn.completed","usage":{"input_tokens":1,"output_tokens":0}}'
    exit 0
    ;;
  FAIL)
    printf 'simulated failure\n' >&2
    printf '%s\n' '{"type":"turn.failed","error":{"message":"simulated failure"}}'
    exit 7
    ;;
  SLEEP)
    trap 'exit 1' INT
    while :; do sleep 1; done
    ;;
  *)
    printf 'unknown mode: %s\n' "$mode" >&2
    exit 9
    ;;
esac
EOF
chmod +x "$CODEX_BIN/codex"

cat > "$SETSID_BIN/setsid" <<'EOF'
#!/bin/bash
[ "${1:-}" = "-f" ] || exit 64
shift
exec perl -e 'exit 0 if fork; use POSIX (); POSIX::setsid() or die; exec @ARGV or die' "$@"
EOF
chmod +x "$SETSID_BIN/setsid"

WORKSPACE_ONE="$TEST_ROOT/plain-workspace"
RUN_ONE="$TEST_ROOT/plain-run"
launch_run "$WORKSPACE_ONE" "$RUN_ONE" SUCCESS "$BASE_PATH" \
  > "$TEST_ROOT/launch-one.stdout" 2> "$TEST_ROOT/launch-one.stderr"
wait_for_terminal "$RUN_ONE"
RESOLVED_RUN_ONE="$(cd "$(dirname "$RUN_ONE")" && pwd -P)/$(basename "$RUN_ONE")"
[ ! -s "$TEST_ROOT/launch-one.stdout" ] || fail "launcher leaked stdout"
[ ! -s "$TEST_ROOT/launch-one.stderr" ] || fail "launcher leaked stderr"
grep -Fq "run=$RESOLVED_RUN_ONE" "$RUN_ONE.manifest" || fail "launch manifest has no run path"
grep -Fq "report=$RESOLVED_RUN_ONE/report.md" "$RUN_ONE.manifest" || fail "launch manifest has no report path"
grep -q '^thread=mock-thread$' "$RUN_ONE.manifest" || fail "launch manifest has no thread ID"
grep -q '^provenance=' "$RUN_ONE.manifest" || fail "launch manifest has no provenance"
grep -q 'payload-token' "$RUN_ONE.manifest" && fail "launch manifest leaked prompt content"
grep -q '^exit=0 handoff=ready ' "$RUN_ONE/result.txt" || fail "ready marker missing"
grep -q 'model=@cli effort=@cli fast_requested=@cli tier=@cli cyber_access_program=@cli network=no ignore_user_config=no skip_git_repo_check=no' "$RUN_ONE/result.txt" || fail "default provenance drifted"
grep -q '^cyber_access_program=omitted$' "$RUN_ONE/stderr.log" || fail "omitted Cyber access program reached codex"
EXPECTED_PACKET_SHA=$(openssl dgst -sha256 -r "$RUN_ONE/prompt.md" | awk '{print $1}')
grep -q "host_route=launcher-subagent host_model=fixture-host routing_reason=default packet_sha256=$EXPECTED_PACKET_SHA" "$RUN_ONE/result.txt" || fail "host provenance or packet hash drifted"
grep -q '^model=omitted effort=omitted tier=omitted ignore_user_config=no skip_git_repo_check=no$' "$RUN_ONE/stderr.log" || fail "unspecified settings overrode CLI defaults"
grep -q 'payload-token-SUCCESS' "$RUN_ONE/report.md" || fail "stdin prompt did not reach report"
[ ! -e "$RUN_ONE/final.md" ] || fail "obsolete final.md was created"
status_of "$RUN_ONE" | grep -q '^state    DONE exit=0 handoff=ready' || fail "DONE status missing"
pass "Perl fallback keeps every Codex channel in files"

WORKSPACE_TWO="$TEST_ROOT/workspace 한글 [x] \$dollar \"quote\" pgid=1 thread=wrong"
RUN_TWO="$WORKSPACE_TWO/.agent-runs/codex/run with spaces"
launch_run "$WORKSPACE_TWO" "$RUN_TWO" SUCCESS "$SETSID_BIN:$BASE_PATH" \
  > "$TEST_ROOT/launch-two.stdout" 2> "$TEST_ROOT/launch-two.stderr"
wait_for_terminal "$RUN_TWO"
RESOLVED_WORKSPACE_TWO=$(cd "$WORKSPACE_TWO" && pwd -P)
grep -Fq "workspace=$RESOLVED_WORKSPACE_TWO " "$RUN_TWO/result.txt" || fail "complex workspace path changed"
grep -q '^exit=0 handoff=ready ' "$RUN_TWO/result.txt" || fail "setsid branch did not finish"
[ ! -s "$TEST_ROOT/launch-two.stdout" ] || fail "setsid branch leaked stdout"
[ ! -s "$TEST_ROOT/launch-two.stderr" ] || fail "setsid branch leaked stderr"
grep -q '^thread=mock-thread$' "$RUN_TWO.manifest" || fail "workspace path forged thread metadata"
pass "setsid selection preserves spaces, Unicode, quotes, and dollar signs"

RUN_THREE="$TEST_ROOT/missing-run"
launch_run "$WORKSPACE_ONE" "$RUN_THREE" MISSING "$BASE_PATH"
wait_for_terminal "$RUN_THREE"
grep -q '^exit=0 handoff=incomplete ' "$RUN_THREE/result.txt" || fail "missing handoff marker absent"
status_of "$RUN_THREE" | grep -q '^state    INCOMPLETE exit=0 handoff=incomplete' || fail "INCOMPLETE status missing"
pass "clean exit without report is not reported as DONE"

RUN_FOUR="$TEST_ROOT/failing-run"
launch_run "$WORKSPACE_ONE" "$RUN_FOUR" FAIL "$BASE_PATH"
wait_for_terminal "$RUN_FOUR"
grep -q '^exit=7 handoff=incomplete ' "$RUN_FOUR/result.txt" || fail "failure terminal record absent"
grep -q 'simulated failure' "$RUN_FOUR/stderr.log" || fail "stderr was not captured"
STATUS_FOUR=$(status_of "$RUN_FOUR")
printf '%s\n' "$STATUS_FOUR" | grep -q '^state    EXITED exit=7 handoff=incomplete' || fail "EXITED status missing"
printf '%s\n' "$STATUS_FOUR" | grep -q 'do not retry automatically' || fail "EXITED hint encouraged an unclassified retry"
pass "non-zero exit and stderr remain file-backed"

RUN_FIVE="$TEST_ROOT/died-run"
launch_run "$WORKSPACE_ONE" "$RUN_FIVE" SLEEP "$BASE_PATH"
wait_for_provenance "$RUN_FIVE"
status_of "$RUN_FIVE" | grep -q '^state    RUNNING' || fail "live group was not RUNNING"
if PATH="$BASE_PATH" /bin/bash "$LAUNCHER" --workspace "$WORKSPACE_ONE" \
  --packet "$RUN_ONE.packet.md" --resume-from "$RUN_FIVE" \
  --run-dir "$TEST_ROOT/concurrent-resume" --host-route direct-main \
  --host-model unavailable --routing-reason resume-inherited \
  > "$TEST_ROOT/concurrent-resume.stdout" 2> "$TEST_ROOT/concurrent-resume.stderr"; then
  fail "active source allowed another turn"
fi
[ ! -e "$TEST_ROOT/concurrent-resume" ] || fail "active resume created a run"
watch_terminal_or_death "$RUN_FIVE" &
WATCHER=$!
PG=$(sed -n '1s/.*pgid=\([0-9]*\).*/\1/p' "$RUN_FIVE/result.txt")
[ -n "$PG" ] || fail "died run has no pgid"
kill -KILL -"$PG"
wait "$WATCHER" || fail "watcher did not wake after death"
grep -q '^exit=' "$RUN_FIVE/result.txt" 2>/dev/null && fail "killed wrapper wrote a false terminal record"
status_of "$RUN_FIVE" | grep -q '^state    DIED' || fail "DIED status missing"
pass "the same quiet run moves from RUNNING to DIED only after group death"

RUN_SIX_A="$TEST_ROOT/concurrent-a"
RUN_SIX_B="$TEST_ROOT/concurrent-b"
launch_run "$WORKSPACE_ONE" "$RUN_SIX_A" SUCCESS "$BASE_PATH"
launch_run "$WORKSPACE_ONE" "$RUN_SIX_B" SUCCESS "$SETSID_BIN:$BASE_PATH"
wait_for_terminal "$RUN_SIX_A"
wait_for_terminal "$RUN_SIX_B"
grep -q '^exit=0 handoff=ready ' "$RUN_SIX_A/result.txt" || fail "concurrent run A failed"
grep -q '^exit=0 handoff=ready ' "$RUN_SIX_B/result.txt" || fail "concurrent run B failed"
pass "independent read-only runs keep separate handoffs"

RUN_SEVEN="$TEST_ROOT/cancelled-run"
launch_run "$WORKSPACE_ONE" "$RUN_SEVEN" SLEEP "$BASE_PATH"
wait_for_provenance "$RUN_SEVEN"
PG=$(sed -n '1s/.*pgid=\([0-9]*\).*/\1/p' "$RUN_SEVEN/result.txt")
[ -n "$PG" ] || fail "cancelled run has no pgid"
kill -INT -"$PG"
wait_for_terminal "$RUN_SEVEN"
status_of "$RUN_SEVEN" | grep -q '^state    EXITED exit=' || fail "cancelled run did not retain terminal state"
grep -q 'handoff=incomplete' "$RUN_SEVEN/result.txt" || fail "cancelled run claimed a ready handoff"
pass "graceful group cancellation stays EXITED rather than DIED"

RUN_EIGHT="$TEST_ROOT/unknown-run"
mkdir -p "$RUN_EIGHT"
: > "$RUN_EIGHT/events.jsonl"
printf 'sandbox=read-only workspace=%s started=%s\n' \
  "$WORKSPACE_ONE" "$(date -u +%FT%TZ)" > "$RUN_EIGHT/result.txt"
status_of "$RUN_EIGHT" | grep -q '^state    UNKNOWN' || fail "missing pgid did not degrade to UNKNOWN"
pass "truncated provenance degrades to UNKNOWN without guessing"

RUN_NINE="$TEST_ROOT/explicit-run"
launch_run "$WORKSPACE_ONE" "$RUN_NINE" SUCCESS "$BASE_PATH" \
  fixture-model xhigh no yes yes
wait_for_terminal "$RUN_NINE"
grep -q 'model=fixture-model effort=xhigh fast_requested=no tier=default' "$RUN_NINE/result.txt" || fail "explicit provenance drifted"
grep -q 'model=fixture-model effort=xhigh tier=default' "$RUN_NINE/stderr.log" || fail "explicit settings did not reach codex"
grep -q 'ignore_user_config=yes skip_git_repo_check=yes' "$RUN_NINE/result.txt" || fail "explicit safety flags were not recorded"
grep -q 'ignore_user_config=yes skip_git_repo_check=yes' "$RUN_NINE/stderr.log" || fail "explicit safety flags did not reach codex"
pass "explicit config and git-check flags reach the delegated process"

RUN_TEN="$TEST_ROOT/explicit-fast-run"
launch_run "$WORKSPACE_ONE" "$RUN_TEN" SUCCESS "$BASE_PATH" fixture-model low yes
wait_for_terminal "$RUN_TEN"
grep -q 'model=fixture-model effort=low fast_requested=yes tier=priority' "$RUN_TEN/result.txt" || fail "Fast provenance drifted"
grep -q 'model=fixture-model effort=low tier=priority' "$RUN_TEN/stderr.log" || fail "explicit Fast setting did not reach codex"
pass "explicit Fast request is represented separately from effort"

RUN_ELEVEN="$TEST_ROOT/invalid-fast-run"
PACKET_ELEVEN="$TEST_ROOT/invalid-fast-packet.md"
printf 'SUCCESS\n' > "$PACKET_ELEVEN"
if PATH="$BASE_PATH" /bin/bash "$LAUNCHER" --workspace "$WORKSPACE_ONE" \
  --sandbox read-only --packet "$PACKET_ELEVEN" --run-dir "$RUN_ELEVEN" \
  --fast-requested inferred --host-route direct-main --host-model unavailable \
  --routing-reason default > "$TEST_ROOT/invalid-fast.stdout" \
  2> "$TEST_ROOT/invalid-fast.stderr"; then
  fail "invalid Fast assertion was accepted"
fi
[ ! -e "$RUN_ELEVEN" ] || fail "invalid Fast assertion created a run"
grep -q -- '--fast-requested must be yes or no' "$TEST_ROOT/invalid-fast.stderr" ||
  fail "invalid Fast assertion did not explain the failure"
pass "invalid Fast assertions fail before run creation"

RUN_TWELVE="$TEST_ROOT/resumed-run"
PACKET_TWELVE="$TEST_ROOT/resumed-packet.md"
printf 'SUCCESS\npayload-token-RESUME\n' > "$PACKET_TWELVE"
PATH="$BASE_PATH" /bin/bash "$LAUNCHER" --workspace "$WORKSPACE_ONE" \
  --packet "$PACKET_TWELVE" --resume-from "$RUN_TEN" --run-dir "$RUN_TWELVE" \
  --host-route launcher-subagent --host-model fixture-host \
  --routing-reason resume-inherited \
  > "$RUN_TWELVE.manifest" 2> "$TEST_ROOT/resumed-launch.stderr"
wait_for_terminal "$RUN_TWELVE"
[ ! -s "$TEST_ROOT/resumed-launch.stderr" ] || fail "resume launcher leaked stderr"
grep -q 'thread=mock-thread resumed_from=explicit-fast-run' "$RUN_TWELVE/result.txt" || fail "resume provenance lost its source"
grep -q 'model=fixture-model effort=low fast_requested=yes tier=priority' "$RUN_TWELVE/result.txt" || fail "resume did not inherit route"
grep -q '^model=fixture-model effort=low tier=priority ' "$RUN_TWELVE/stderr.log" || fail "resume lost explicit settings"
grep -q 'ignore_user_config=no skip_git_repo_check=no' "$RUN_TWELVE/result.txt" || fail "resume did not inherit safety flags"
grep -q 'host_route=launcher-subagent host_model=fixture-host routing_reason=resume-inherited packet_sha256=' "$RUN_TWELVE/result.txt" || fail "resume lost current host provenance"
grep -q '^thread=mock-thread$' "$RUN_TWELVE.manifest" || fail "resume manifest lost its thread"
grep -q 'payload-token-RESUME' "$RUN_TWELVE/report.md" || fail "resume packet did not reach Codex"
pass "resume inherits explicit provenance through the same launcher"

RECOVERED_MANIFEST="$TEST_ROOT/recovered.manifest"
CALLS_BEFORE_RECOVERY=$(wc -l < "$CODEX_CALL_LOG" | tr -d ' ')
PATH="$BASE_PATH" /bin/bash "$LAUNCHER" --recover-manifest \
  --run-dir "$RUN_ONE" --packet "$RUN_ONE.packet.md" > "$RECOVERED_MANIFEST"
CALLS_AFTER_RECOVERY=$(wc -l < "$CODEX_CALL_LOG" | tr -d ' ')
cmp -s "$RUN_ONE.manifest" "$RECOVERED_MANIFEST" || fail "recovered manifest differs from launch manifest"
[ "$CALLS_BEFORE_RECOVERY" = "$CALLS_AFTER_RECOVERY" ] || fail "manifest recovery launched Codex again"
pass "lost launcher output is recovered from the preselected run without relaunch"

RUN_FOURTEEN="$TEST_ROOT/bad-recovery-run"
mkdir -p "$RUN_FOURTEEN"
cp "$RUN_ONE.packet.md" "$RUN_FOURTEEN/prompt.md"
cp "$RUN_ONE/run.sh" "$RUN_FOURTEEN/run.sh"
printf 'sandbox=read-only host_route=launcher-subagent host_model=fixture-host routing_reason=default packet_sha256=wrong\n' \
  > "$RUN_FOURTEEN/result.txt"
if PATH="$BASE_PATH" /bin/bash "$LAUNCHER" --recover-manifest \
  --run-dir "$RUN_FOURTEEN" --packet "$RUN_ONE.packet.md" \
  > "$TEST_ROOT/bad-recovery.stdout" 2> "$TEST_ROOT/bad-recovery.stderr"; then
  fail "invalid existing run was adopted"
fi
grep -q 'recovery provenance does not match packet hash' "$TEST_ROOT/bad-recovery.stderr" ||
  fail "invalid recovery did not explain the provenance failure"
pass "an existing path without matching provenance is a contract failure"

RUN_FIFTEEN="$TEST_ROOT/direct-fallback-run"
launch_run "$WORKSPACE_ONE" "$RUN_FIFTEEN" SUCCESS "$BASE_PATH" \
  fixture-model xhigh no no no direct-main unavailable manifest-delivery-failure
wait_for_terminal "$RUN_FIFTEEN"
grep -q 'host_route=direct-main host_model=unavailable routing_reason=manifest-delivery-failure' "$RUN_FIFTEEN/result.txt" || fail "direct fallback route was not recorded"
pass "direct fallback through an absent preselected path records its route"

RUN_FULL_ACCESS="$TEST_ROOT/runs/full-access-default"
launch_run "$WORKSPACE_ONE" "$RUN_FULL_ACCESS" SUCCESS "$BASE_PATH" \
  "" "" "" no no direct-main unavailable default omit no
wait_for_terminal "$RUN_FULL_ACCESS"
grep -q '^sandbox=danger-full-access ' "$RUN_FULL_ACCESS/result.txt" ||
  fail "omitted sandbox did not record danger-full-access"
grep -qx 'codex_sandbox=danger-full-access' "$RUN_FULL_ACCESS/stderr.log" ||
  fail "omitted sandbox did not pass danger-full-access to Codex"
grep -qx 'network_access=inherited' "$RUN_FULL_ACCESS/stderr.log" ||
  fail "full access run passed a workspace-write network override"
pass "a new thread without --sandbox runs with danger-full-access"

PACKET_SIXTEEN="$TEST_ROOT/no-run-dir.packet.md"
printf 'SUCCESS\n' > "$PACKET_SIXTEEN"
if PATH="$BASE_PATH" /bin/bash "$LAUNCHER" --workspace "$WORKSPACE_ONE" \
  --sandbox read-only --packet "$PACKET_SIXTEEN" --host-route direct-main \
  --host-model unavailable --routing-reason default \
  > "$TEST_ROOT/no-run-dir.stdout" 2> "$TEST_ROOT/no-run-dir.stderr"; then
  fail "launch without a preselected run path succeeded"
fi
grep -q -- '--run-dir is required' "$TEST_ROOT/no-run-dir.stderr" ||
  fail "missing run path did not explain the failure"
pass "every launch requires a main-selected absent run path"


# Recovery must parse the typed event even after a warning and JSON whitespace.
printf '%s\n' '{"type":"error","message":"non-fatal warning"}' \
  '{"thread_id": "mock-thread", "type": "thread.started"}' > "$RUN_ONE/events.jsonl"
THREAD=$(node "$RENDERER" "$RUN_ONE/events.jsonl" --thread)
[ "$THREAD" = mock-thread ] || fail "typed thread event was not recovered"
# Preserve a terminal legacy record without handoff metadata for report checks.
printf 'sandbox=read-only\nexit=0\n' > "$RUN_EIGHT/result.txt"
printf 'legacy report\n' > "$RUN_EIGHT/report.md"
status_of "$RUN_EIGHT" | grep -q '^state    DONE' || fail "legacy report was not accepted"
rm "$RUN_EIGHT/report.md"
status_of "$RUN_EIGHT" | grep -q '^state    INCOMPLETE' || fail "legacy empty report was still DONE"
pass "typed thread events and legacy handoffs retain their meaning"

# Completion is based on the present captured file, including legacy terminals.
rm "$RUN_ONE/report.md"
status_of "$RUN_ONE" | grep -q '^state    INCOMPLETE' || fail "missing captured report was still DONE"
printf 'sandbox=read-only\nexit=01 handoff=ready finished=2026-01-01T00:00:00Z\n' > "$RUN_EIGHT/result.txt"
status_of "$RUN_EIGHT" | grep -q '^state    EXITED' || fail "nonzero exit 01 was read as zero"
pass "current report presence and exact zero exit govern completion"

# A source whose liveness is unknown must not start a concurrent turn.
UNKNOWN_SOURCE="$TEST_ROOT/unknown-resume-source"
mkdir "$UNKNOWN_SOURCE"
printf '{"type":"thread.started","thread_id":"mock-thread"}\n' > "$UNKNOWN_SOURCE/events.jsonl"
printf 'sandbox=read-only model=fixture-model effort=xhigh\n' > "$UNKNOWN_SOURCE/result.txt"
if PATH="$BASE_PATH" /bin/bash "$LAUNCHER" --workspace "$WORKSPACE_ONE" \
  --packet "$PACKET_TWELVE" --resume-from "$UNKNOWN_SOURCE" \
  --run-dir "$TEST_ROOT/unknown-resume" --host-route direct-main \
  --host-model unavailable --routing-reason resume-inherited \
  > "$TEST_ROOT/unknown-resume.stdout" 2> "$TEST_ROOT/unknown-resume.stderr"; then
  fail "unknown source liveness permitted a second turn"
fi
[ ! -e "$TEST_ROOT/unknown-resume" ] || fail "unknown source created a run"
pass "unknown source liveness blocks resume without changing artifacts"

# A false network grant must override a permissive user configuration.
NETWORK_RUN="$TEST_ROOT/network-denied"
launch_run "$WORKSPACE_ONE" "$NETWORK_RUN" SUCCESS "$BASE_PATH" \
  fixture-model xhigh no no no direct-main unavailable default workspace-write no
wait_for_terminal "$NETWORK_RUN"
grep -q '^network_access=false$' "$NETWORK_RUN/stderr.log" || fail "network=no inherited user configuration"
NETWORK_ALLOWED="$TEST_ROOT/network-allowed"
launch_run "$WORKSPACE_ONE" "$NETWORK_ALLOWED" SUCCESS "$BASE_PATH" \
  fixture-model xhigh no no no direct-main unavailable user-explicit workspace-write yes
wait_for_terminal "$NETWORK_ALLOWED"
grep -q '^network_access=true$' "$NETWORK_ALLOWED/stderr.log" || fail "network grant did not reach CLI"
pass "workspace-write network grants are explicit in both directions"

# Stored wrappers are inspectable provenance, not a second launch API.
CALLS_BEFORE_REPLAY=$(wc -l < "$CODEX_CALL_LOG" | tr -d ' ')
if PATH="$BASE_PATH" /bin/bash "$NETWORK_RUN/run.sh" > "$TEST_ROOT/replay.stdout" 2> "$TEST_ROOT/replay.stderr"; then
  fail "stored wrapper replayed a completed task"
fi
CALLS_AFTER_REPLAY=$(wc -l < "$CODEX_CALL_LOG" | tr -d ' ')
[ "$CALLS_BEFORE_REPLAY" = "$CALLS_AFTER_REPLAY" ] || fail "replayed wrapper invoked Codex again"
pass "stored wrapper refuses a second execution"

# A path basename is data, even when it spells a runtime option.
OPTION_SOURCE="$TEST_ROOT/--version"
launch_run "$WORKSPACE_ONE" "$OPTION_SOURCE" SUCCESS "$BASE_PATH"
wait_for_terminal "$OPTION_SOURCE"
OPTION_RESUME="$TEST_ROOT/option-name-resume"
PATH="$BASE_PATH" /bin/bash "$LAUNCHER" --workspace "$WORKSPACE_ONE" \
  --packet "$RUN_ONE.packet.md" --resume-from "$OPTION_SOURCE" \
  --run-dir "$OPTION_RESUME" --host-route direct-main \
  --host-model unavailable --routing-reason resume-inherited \
  > "$TEST_ROOT/option-name-resume.manifest" 2> "$TEST_ROOT/option-name-resume.stderr"
wait_for_terminal "$OPTION_RESUME"
grep -q ' resumed_from=--version model=' "$OPTION_RESUME/result.txt" || fail "source basename was interpreted as a runtime option"
grep -q '^model=omitted effort=omitted tier=omitted ' "$OPTION_RESUME/stderr.log" || fail "resume overrode CLI defaults"
grep -q '^cyber_access_program=omitted$' "$OPTION_RESUME/stderr.log" || fail "resume added a Cyber access program"
pass "resume basename remains data when it begins with an option prefix"

# A Cyber access program is a per-turn request: explicit values are recorded,
# passed through, and replayed on resume like the other route fields.
CYBER_RUN="$TEST_ROOT/cyber-run"
launch_run "$WORKSPACE_ONE" "$CYBER_RUN" SUCCESS "$BASE_PATH" \
  "" "" "" no no launcher-subagent fixture-host user-explicit read-only no \
  fixture_program
wait_for_terminal "$CYBER_RUN"
grep -q 'tier=@cli cyber_access_program=fixture_program network=no' "$CYBER_RUN/result.txt" || fail "Cyber access program provenance drifted"
grep -q '^cyber_access_program=fixture_program$' "$CYBER_RUN/stderr.log" || fail "Cyber access program did not reach codex"
grep -q '^model=omitted effort=omitted tier=omitted ' "$CYBER_RUN/stderr.log" || fail "Cyber access program changed other route defaults"
grep -Fq 'cyber_access_program=fixture_program' "$CYBER_RUN.manifest" || fail "launch manifest lost the Cyber access program"
pass "explicit Cyber access program is recorded and reaches the delegated process"

CYBER_REPLAY="$TEST_ROOT/cyber-replay"
PATH="$BASE_PATH" /bin/bash "$LAUNCHER" --workspace "$WORKSPACE_ONE" \
  --packet "$PACKET_TWELVE" --resume-from "$CYBER_RUN" --run-dir "$CYBER_REPLAY" \
  --host-route direct-main --host-model unavailable \
  --routing-reason resume-inherited > "$CYBER_REPLAY.manifest"
wait_for_terminal "$CYBER_REPLAY"
grep -q 'cyber_access_program=fixture_program network=no' "$CYBER_REPLAY/result.txt" || fail "resume did not replay the Cyber access program"
grep -q '^cyber_access_program=fixture_program$' "$CYBER_REPLAY/stderr.log" || fail "resumed turn did not request the Cyber access program"
CYBER_OVERRIDE="$TEST_ROOT/cyber-override"
PATH="$BASE_PATH" /bin/bash "$LAUNCHER" --workspace "$WORKSPACE_ONE" \
  --packet "$PACKET_TWELVE" --resume-from "$CYBER_RUN" --run-dir "$CYBER_OVERRIDE" \
  --cyber-access-program other_program --host-route direct-main \
  --host-model unavailable --routing-reason user-explicit > "$CYBER_OVERRIDE.manifest"
wait_for_terminal "$CYBER_OVERRIDE"
grep -q 'cyber_access_program=other_program network=no' "$CYBER_OVERRIDE/result.txt" || fail "resume override was not recorded"
grep -q '^cyber_access_program=other_program$' "$CYBER_OVERRIDE/stderr.log" || fail "resume override did not reach codex"
pass "resume replays an explicit Cyber access program unless overridden"

# Records written before the field existed could not request a program.
LEGACY_SOURCE="$TEST_ROOT/legacy-cyber-source"
mkdir "$LEGACY_SOURCE"
cp "$RUN_TEN/events.jsonl" "$LEGACY_SOURCE/events.jsonl"
sed 's/ cyber_access_program=[^ ]*//' "$RUN_TEN/result.txt" > "$LEGACY_SOURCE/result.txt"
grep -q 'cyber_access_program=' "$LEGACY_SOURCE/result.txt" && fail "legacy fixture still has the field"
LEGACY_RESUME="$TEST_ROOT/legacy-cyber-resume"
PATH="$BASE_PATH" /bin/bash "$LAUNCHER" --workspace "$WORKSPACE_ONE" \
  --packet "$PACKET_TWELVE" --resume-from "$LEGACY_SOURCE" --run-dir "$LEGACY_RESUME" \
  --host-route direct-main --host-model unavailable \
  --routing-reason resume-inherited > "$LEGACY_RESUME.manifest"
wait_for_terminal "$LEGACY_RESUME"
grep -q 'tier=priority cyber_access_program=@cli network=no' "$LEGACY_RESUME/result.txt" || fail "legacy source did not resume with the program omitted"
grep -q '^cyber_access_program=omitted$' "$LEGACY_RESUME/stderr.log" || fail "legacy resume requested a Cyber access program"
DUPLICATE_SOURCE="$TEST_ROOT/duplicate-cyber-source"
mkdir "$DUPLICATE_SOURCE"
cp "$CYBER_RUN/events.jsonl" "$DUPLICATE_SOURCE/events.jsonl"
sed '1s/ network=/ cyber_access_program=other_program network=/' "$CYBER_RUN/result.txt" > "$DUPLICATE_SOURCE/result.txt"
if PATH="$BASE_PATH" /bin/bash "$LAUNCHER" --workspace "$WORKSPACE_ONE" \
  --packet "$PACKET_TWELVE" --resume-from "$DUPLICATE_SOURCE" \
  --run-dir "$TEST_ROOT/duplicate-cyber-resume" --host-route direct-main \
  --host-model unavailable --routing-reason resume-inherited \
  > "$TEST_ROOT/duplicate-cyber.stdout" 2> "$TEST_ROOT/duplicate-cyber.stderr"; then
  fail "conflicting Cyber access program provenance was replayed"
fi
[ ! -e "$TEST_ROOT/duplicate-cyber-resume" ] || fail "conflicting provenance created a run"
grep -q -- 'supply --cyber-access-program' "$TEST_ROOT/duplicate-cyber.stderr" || fail "conflicting provenance did not explain the failure"
pass "legacy sources resume with the program omitted and conflicting records are refused"

for bad in 'two words' '@cli' ''; do
  if PATH="$BASE_PATH" /bin/bash "$LAUNCHER" --workspace "$WORKSPACE_ONE" \
    --sandbox read-only --packet "$PACKET_ELEVEN" --run-dir "$TEST_ROOT/bad-cyber-run" \
    --cyber-access-program "$bad" --host-route direct-main --host-model unavailable \
    --routing-reason default > "$TEST_ROOT/bad-cyber.stdout" 2> "$TEST_ROOT/bad-cyber.stderr"; then
    fail "invalid Cyber access program was accepted: $bad"
  fi
  [ ! -e "$TEST_ROOT/bad-cyber-run" ] || fail "invalid Cyber access program created a run: $bad"
  grep -q 'cyber-access-program must be a nonempty metadata token' "$TEST_ROOT/bad-cyber.stderr" || fail "invalid Cyber access program did not explain the failure: $bad"
done
pass "invalid Cyber access program values fail before run creation"

printf 'PASS: %d contract scenarios\n' "$PASS"
