# flall.py LIST LIM: every near miss with one or two compiler flags added or removed
import sys,re,os; sys.path.insert(0,'tools/research/menu'); import vary
from concurrent.futures import ThreadPoolExecutor
F='-fno-strict-aliasing -fno-tree-sink -fno-tree-ter -fno-tree-dominator-opts -fno-ivopts -fno-schedule-insns -fno-reorder-blocks -fno-loop-optimize -fno-tree-loop-optimize -fno-tree-dce -fno-tree-ch -fno-tree-copyrename -fno-tree-pre -fno-gcse -fexceptions -fno-exceptions -fno-if-conversion -fno-if-conversion2 -fno-crossjumping -fno-sched-interblock -fno-sched-spec -fno-regmove -fno-optimize-sibling-calls -fno-tree-fre -fno-tree-vrp -fno-tree-dse -fno-tree-sra -fno-tree-copy-prop -fno-tree-ccp -fno-cse-follow-jumps -fno-cse-skip-blocks -fno-rerun-cse-after-loop -fno-guess-branch-probability -fno-expensive-optimizations -fno-rtti -fno-peephole2 -fno-schedule-insns2 -fno-rename-registers -fno-caller-saves -fno-delete-null-pointer-checks -fno-split-ivs-in-unroller -fno-tree-lim -fno-tree-store-ccp -fno-tree-store-copy-prop -fno-tree-salias -fno-thread-jumps -funroll-loops -fno-inline-functions-called-once -fno-merge-constants -fno-branch-count-reg'.split()
L=[l.split() for l in open(sys.argv[1])]; L=[(float(a),b) for a,b in L if float(a)<=float(sys.argv[2])]
def run(x):
    z0,f=x; s=vary.resolve(open(f).read()); a=re.search(r'// for: (\w+)',s)[1]; m=re.search(r'// flags: (.*)',s); cur=m[1].split(); R=[]
    def sc(fl):
        try: return vary.score(s[:m.start(1)]+' '.join(fl)+s[m.end(1):])[0]
        except Exception: return 9
    best=(z0,cur)
    for r in range(2):
        b0=best
        for g in F:
            n=[c for c in b0[1] if c!=g] if g in b0[1] else b0[1]+[g]
            z=sc(n)
            if z<best[0]-1e-9: best=(z,n)
            if z==0: break
        if best is b0 or best[0]==0: break
    if best[0]<z0:
        t=s[:m.start(1)]+' '.join(best[1])+s[m.end(1):]; os.makedirs('build/menu/uf',exist_ok=True); open('build/menu/uf/%s.cpp'%a,'w').write(t)
        if best[0]==0: open('build/try/ti/done/%s.cpp'%a,'w').write(t)
        print(a,z0,best[0],' '.join(best[1]),flush=True)
with ThreadPoolExecutor(int(os.environ.get('J','3'))) as ex: list(ex.map(run,L))
print('END')
