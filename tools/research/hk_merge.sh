#!/bin/sh
# Finish a merge of origin/main: rebuild the generated output and list what
# either side matched and the result lost. Run after `git merge origin/main`
# (progress/ conflicts are resolved here), with build/mine.log = our last check.
#   sh tools/research/hk_merge.sh        then commit
git checkout --theirs progress 2>/dev/null; git add progress
python3 - <<'P'
import json, subprocess
r = json.loads(subprocess.run(['git', 'show', 'origin/main:progress/report.json'], capture_output=True, text=True).stdout)
s = {int(f['metadata']['virtualAddress']) for u in r['units'] for f in u.get('functions', []) if float(f.get('fuzzyMatchPercent', 0)) == 100.0}
s |= {int(l[:8], 16) for l in open('build/mine.log') if ' MATCH ' in l}
open('build/union.log', 'w').write(''.join('%08x 100.00%% MATCH\n' % a for a in sorted(s)))
P
sh tools/lift_all.sh python3 > build/lift_all.out 2>&1
python3 tools/port_usa.py --write > /dev/null
python3 tools/check.py -v > build/check.log 2>/dev/null
grep "functions match" build/check.log
sh tools/research/lost.sh build/union.log build/check.log
