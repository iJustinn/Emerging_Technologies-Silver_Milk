#!/bin/zsh
# usage: stage_v111.sh <old RunID> <new RunID> — copies the attachment (renamed) and rewrites message.txt for project 1.1.1 / freeze D-83
O="$1"; N="$2"; mkdir -p runs/$N
for f in runs/$O/*; do b=${f:t}; [[ -f $f && $b != message.txt && $b != *check.txt ]] && cp "$f" "runs/$N/${b/$O/$N}"; done
sed -e "s/\[Run $O\]/[Run $N]/" -e 's/frozen version 1.1-design (freeze D-81)/frozen version 1.1.1 (freeze D-83)/' -e 's/project "Silver-Milk MoE 1.1"/project "Silver-Milk MoE 1.1.1"/' -e 's/"Silver-Milk MoE master · Lab 10 · 1.1-design" (6,856 characters)/"Silver-Milk MoE master · Lab 11 · 1.1.1" (6,966 characters)/' -e 's/00_moe_rules.md and the seven/00_moe_rules.md (master reference 1.1.1) and the seven/' -e "s/$O/$N/g" runs/$O/message.txt > runs/$N/message.txt
grep -c "1.1.1" runs/$N/message.txt >/dev/null || echo "WARN no 1.1.1 in $N"
