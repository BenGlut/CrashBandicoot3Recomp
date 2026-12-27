#!/bin/bash
# run.sh <build folder> <script.py> [arguments]: start the game hidden and silent on port 4375 with its own memory cards, run the script, stop the game.
# A game run is heavy: tools/heavy_lock.sh crash3-first tools/run/run.sh build-release tools/run/first_run.py
# RES=<lines> (960 for 4x) draws at more than the console's size, to compare pictures.
# Started over SSH the game may get no window: it is then started again with --headless. The pictures come from the game's video memory, and it runs
# as fast as it can: no speed measured there counts. GAME_WINDOW=--headless asks for that at once.
# PSX_VSYNC=0: with the screen of the computer asleep, a picture that waits for the screen never comes and the game stops after a few frames.
source "$(dirname "$0")/env.sh"; DIR="$1"; SCRIPT="$2"; shift 2; mkdir -p logs/shots saves-test
export PSX_VSYNC=0 SDL_AUDIO_DRIVER=dummy SDL_AUDIODRIVER=dummy PSX_DEBUG_SERVER=1 PSX_INTERNAL_RESOLUTION="${RES:-native}" PSX_SUPERSAMPLE=1.0 PSX_AA_MODE=off
[ -z "${REAL_SOUND:-}" ] || unset SDL_AUDIO_DRIVER SDL_AUDIODRIVER   # the computer's own sound device: set the game's volume to 0 first
# A second game beside a running one: PSX_PORT=<port> PSX_CARDS=<folder> give it its own port, memory cards and log.
export PSX_PORT="${PSX_PORT:-4375}"; CARDS="${PSX_CARDS:-$W/saves-test}"; LOG=logs/game.log; [ "$PSX_PORT" = 4375 ] || LOG="logs/game-$PSX_PORT.log"; mkdir -p "$CARDS"
listening() { lsof -nP -iTCP:"$PSX_PORT" -sTCP:LISTEN >/dev/null 2>&1; }
listening && { echo "port $PSX_PORT is in use"; exit 1; }
CUE="$(ls ISO/*.cue | head -1)"; G=""; trap '[ -n "$G" ] && { kill $G 2>/dev/null; wait $G 2>/dev/null; }' EXIT
start() {                                   # 0 = the game runs and its debug server listens
  echo "window: $1"
  ( cd "$DIR" && exec ./Crash_Bandicoot_3_Warped --no-launcher "$1" --game game.toml --disc "$W/$CUE" --memcard-dir "$CARDS" --debug-port "$PSX_PORT" ) > "$LOG" 2>&1 &
  G=$!
  for _ in $(seq 120); do listening && return 0; kill -0 $G 2>/dev/null || return 1; sleep 0.5; done
  return 1
}
MODE="${GAME_WINDOW:---hidden-window}"
if ! start "$MODE"; then
  echo "the game did not start:"; tail -5 "$LOG"; cp "$LOG" logs/game-first-try.log
  [ "$MODE" = --headless ] && exit 1
  kill $G 2>/dev/null; wait $G 2>/dev/null; start --headless || { tail -20 "$LOG"; exit 1; }
fi
"$PY" "$SCRIPT" "$@"; RC=$?
tail -20 "$LOG"; exit $RC
