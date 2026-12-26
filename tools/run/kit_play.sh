#!/bin/bash
# kit_play.sh <unpacked kit, already built> <disc .cue> [minutes]: the new player's run of a kit: title, New Game, save, quit, start, load, a level.
# Real sound device with the volume at 0 in settings.toml, hidden window, memory cards where the kit puts them. It measures sound: start it
# through shared/alone.sh. The setup window is not driven: build the kit first with the two commands of the README.
source "$(dirname "$0")/env.sh"; KIT="$(cd "$1" && pwd)"; CUE="$(cd "$(dirname "$2")" && pwd)/$(basename "$2")"; MIN="${3:-2}"; B="$KIT/build-release"
export PSX_PORT=4375 PSX_CARDS="$KIT/saves" PSX_VSYNC=0 PSX_DEBUG_SERVER=1
listening() { lsof -nP -iTCP:4375 -sTCP:LISTEN >/dev/null 2>&1; }
listening && { echo "port 4375 is in use"; exit 1; }
printf '[audio]\nvolume = 0\n' > "$B/settings.toml"
G=""; stop() { [ -n "$G" ] && { kill $G 2>/dev/null; wait $G 2>/dev/null; }; G=""; }; trap stop EXIT
start() {
  ( cd "$B" && exec ./Crash_Bandicoot_3_Warped --no-launcher --hidden-window --game game.toml --disc "$CUE" --debug-port 4375 ) > "logs/kit-$1.log" 2>&1 & G=$!
  for _ in $(seq 120); do listening && return 0; kill -0 $G 2>/dev/null || break; sleep 0.5; done
  echo "the game did not start:"; tail -5 "logs/kit-$1.log"; exit 1
}
if grep -q BESCES-01420 "$PSX_CARDS/card1.mcd" 2>/dev/null; then echo "this kit already has a save: load it (unpack again for the whole run)"
else start save; "$PY" tools/run/route.py save || exit 1; stop; sleep 2; fi
start play; "$PY" tools/run/route.py play "$MIN"; RC=$?
echo "lines on sound gaps in the game log: $(grep -ci underrun logs/kit-play.log)"; exit $RC
