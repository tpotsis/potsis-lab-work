#!/bin/bash
# Run Paul and Bonam on this computer from the GitHub work backup (tpotsis/potsis-lab-work).
#   git clone git@github.com:tpotsis/potsis-lab-work.git ~/potsis-lab-work
#   bash ~/potsis-lab-work/lab/restore_local.sh
# Needs: macOS or Linux (Windows: WSL), python3, git, rsync, tmux, Claude Code logged in,
# and your GitHub SSH key with access to tpotsis/potsis-lab-data.
set -e
W="$(cd "$(dirname "$0")/.." && pwd)"
need() { command -v "$1" >/dev/null || { echo "MISSING: $1 ($2)"; exit 1; }; }
need python3 "Python 3.9 or newer"; need git "git"; need rsync "rsync"; need tmux "brew install tmux / apt install tmux"
need claude "install Claude Code, run claude once and log in"
L="$HOME/potsis-lab"; S="$HOME/potsis-scratch"; P="$HOME/potsis-project"; PY="$(command -v python3)"
[ -e "$L/bin/lab" ] && { echo "$L already exists; move it away first"; exit 1; }
mkdir -p "$L" "$S/potsis-lab" "$P"
rsync -a "$W/lab/" "$L/"
# The files each student uses, back at their places (cluster paths mapped to this computer)
grep -E '^- [a-z]+/(bench|files/[^ ]+) <- ' "$W/README.md" | while read -r _ rel _ src; do
  dst=$(echo "$src" | sed -e "s#^/scratch/potsis#$S#" -e "s#^/project/6076309/potsis#$P#" -e "s#^/home/potsis/projects/def-statho/potsis#$P#")
  mkdir -p "$dst"; rsync -a "$W/$rel/" "$dst/"; echo "restored $dst"
done
# Paths and Python in the code, briefs and settings
grep -rl -e /home/potsis -e /scratch/potsis -e /project/6076309 -e /usr/bin/python3 "$L" 2>/dev/null | grep -v '/state/' | while read -r f; do
  sed -i.bak -e "s#/home/potsis/projects/def-statho/potsis#$P#g" -e "s#/project/6076309/potsis#$P#g" -e "s#/lustre0[0-9]/project/6076309/potsis#$P#g" \
    -e "s#/home/potsis/potsis-lab#$L#g" -e "s#/scratch/potsis#$S#g" -e "s#/usr/bin/python3#$PY#g" "$f" && rm -f "$f.bak"
done
sed -i.bak "1s#.*#\#!$PY#" "$L/bin/lab" && rm -f "$L/bin/lab.bak"; chmod +x "$L/bin/lab"
"$PY" - "$L/config.json" "$(command -v claude)" <<'PYEOF'
import json, sys
p, claude = sys.argv[1], sys.argv[2]
c = json.load(open(p))
c["claude_bin"] = claude
c["git_remote"] = c["git_remote"].replace("git@github-potsislab-data:", "git@github.com:")
c.setdefault("clusters", {})["local"] = {"slurm_account": "none", "core_cap": 0, "node_cores": 0, "node_mem": "", "real_paths": []}
for sid in (c.get("work_backup") or {}).get("students", {}):
    c["students"][sid]["cluster"] = "local"
wb = c.get("work_backup") or {}
if wb.get("remote"):
    wb["remote"] = wb["remote"].replace("git@github-potsislab-work:", "git@github.com:")
json.dump(c, open(p, "w"), indent=2)
PYEOF
printf 'export SCRATCH="%s"\nexport LAB_CLUSTER=local\n' "$S" > "$HOME/.potsis-lab.env"
. "$HOME/.potsis-lab.env"
SIDS=$("$PY" -c "import json;print(' '.join(json.load(open('$L/config.json'))['work_backup']['students']))")
"$L/bin/lab" init $SIDS
echo
echo "Ready. Trust each student folder once (accept, then /exit):"
for s in $SIDS; do echo "  cd $L/students/$s && claude"; done
echo "Then stop them on the cluster (lab stop $SIDS there, if it still runs) and start them here:"
echo "  . ~/.potsis-lab.env && $L/bin/lab start $SIDS"
