#!/bin/bash
# shot.sh page[#hash] out.png width height
R=/mnt/c/Users/ayaan/counterweight-rebrand; mkdir -p $R/shots
P=$(mktemp -d $R/shots/prof.XXXX)
timeout 50 "/mnt/c/Program Files (x86)/Google/Chrome/Application/chrome.exe" --headless=new --disable-gpu --hide-scrollbars --no-first-run --user-data-dir="$(wslpath -w $P)" --virtual-time-budget=6000 --window-size=$3,$4 --screenshot="$(wslpath -w $R/shots)\\$2" "file:///C:/Users/ayaan/counterweight-rebrand/site/$1" >/dev/null 2>&1
ls -la $R/shots/$2
