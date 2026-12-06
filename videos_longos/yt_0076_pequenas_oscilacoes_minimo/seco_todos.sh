#!/bin/bash
cd "$(dirname "$0")"
set -- ${@:-PH PB1 PB2 PB3 PB4 PB5 PA PS}
while [ $# -gt 0 ]; do (./seco.sh $1 >/dev/null 2>&1)& [ -n "$2" ] && (./seco.sh $2 >/dev/null 2>&1)& wait; L="$L $1 $2"; shift; shift; done
for l in $L; do echo "== $l"; grep -aE "^\[borda|^\[fadein|^\[gatilho-sem|^\[largura|flash-total|\[Fm\] AVISO|Error:|^\[estouro|deriva" log_seco_$l.txt | cut -c1-170; ./atrasos.sh $l | grep -v flash; done
