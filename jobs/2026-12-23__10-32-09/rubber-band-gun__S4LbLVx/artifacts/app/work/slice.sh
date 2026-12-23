#!/bin/bash
# slice.sh file.stl...  -> time and grams, in parallel
one(){ g=/tmp/$(basename $1 .stl)_$$.gcode; prusa-slicer -g --load /opt/slicer/mini.ini --load ${INI:-/app/work/print.ini} ${XTRA} -o $g $1 >/tmp/$(basename $1).log 2>&1; echo "$(basename $1) $(grep -E 'filament used \[g\]|printing time \(normal' $g | sed 's/.*= *//' | tr '\n' ' ') $(grep -iE 'warn|error|outside|stabil|support' /tmp/$(basename $1).log | head -3)"; rm -f $g; }
export -f one; export INI XTRA; printf '%s\n' "$@" | xargs -P 6 -I{} bash -c 'one {}'
