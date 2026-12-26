# after a "merge conflicts: config/symbols.txt" stop: merge main keeping both sides' symbol lines
set -e
cd /home/user/land; git checkout -q -- progress 2>/dev/null || true
[ -f "$(git rev-parse --git-path MERGE_HEAD)" ] || git merge --no-commit --no-ff origin/main >/dev/null 2>&1 || true
o=$(git diff --name-only --diff-filter=U | grep -v '^progress/\|^config/symbols.txt$' || true); [ -z "$o" ] || { echo "OTHER CONFLICTS: $o"; exit 1; }
git checkout -q --theirs progress/map.svg progress/report.json 2>/dev/null || true
python3 - <<'P'
import subprocess
g=lambda r:subprocess.run(['git','show',r+':config/symbols.txt'],capture_output=True,text=True,encoding='utf-8').stdout
b=subprocess.run(['git','merge-base','HEAD','origin/main'],capture_output=True,text=True).stdout.strip()
B,H,M=[set(g(r).splitlines()) for r in (b,'HEAD','origin/main')]
s=open('config/symbols.txt',encoding='utf-8').read().splitlines(); out=[]; blk=None
for l in s:
    if l.startswith('<<<<<<< '): blk=[]; continue
    if l.startswith('======='): continue
    if l.startswith('>>>>>>> '): out+=sorted(set(blk),key=lambda x:x[:8]); blk=None; continue
    (out if blk is None else blk).append(l)
gone=(B-H)|(B-M); out=[l for l in out if l not in gone or l in (H-B)|(M-B)]
A=[l[:8] for l in out if l[:2]=='00' or l[:2]=='01']
print('lines',len(out),'sorted',A==sorted(A),'dup',len(A)-len(set(A)),'missing',len(((H|M)-set(out))-gone))
open('config/symbols.txt','w',encoding='utf-8',newline='\n').write('\n'.join(out)+'\n')
P
