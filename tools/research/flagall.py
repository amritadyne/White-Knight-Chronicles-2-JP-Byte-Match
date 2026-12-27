"""Every open template (tpl.py's format) under each -fno flag, and under pairs with the two that help most.

    MAX=0.15 WKC2_JOBS=2 python3 tools/research/flagall.py build/try/DIR/*.cpp

Prints `ADDR old -> new flags [variant] file` when a flag brings the distance
down; exact ones go to build/try/flagged/ with the flag written in."""
import sys, re, glob, os
sys.path[:0]=['tools/research','tools']
import tpl
from tpl import *
FL="-fno-tree-dce -fno-ivopts -fno-tree-loop-optimize -fno-tree-dominator-opts -fno-tree-copyrename -fno-tree-pre -fno-gcse -fno-strict-aliasing -fno-loop-optimize -fno-tree-sink -fno-tree-ter -fno-tree-fre -fno-tree-lrs -fno-tree-ch -fno-schedule-insns -fno-regmove -fno-if-conversion -fno-rerun-loop-opt -fno-peephole2 -fno-tree-dse -fno-tree-copy-prop -fno-guess-branch-probability -fno-cse-follow-jumps -fno-cse-skip-blocks -fno-tree-sra -fno-tree-salias -fno-branch-count-reg -fforce-addr -fno-exceptions -fno-crossjumping -fno-reorder-blocks -fno-thread-jumps -fno-tree-ccp -fno-tree-vrp -fno-caller-saves -fno-move-loop-invariants -fno-delete-null-pointer-checks -fno-if-conversion2 -fno-expensive-optimizations -fno-optimize-sibling-calls -fno-unit-at-a-time -fno-tree-store-ccp -fno-tree-store-copy-prop -fno-web -fno-split-ivs-in-unroller".split()
MAX=float(os.environ.get('MAX','0.15')); done={int(l[:8],16) for l in open('build/check.log') if ' MATCH' in l}
seen=set()
for p in sys.argv[1:]:
    try:
        src=Path(p).read_text(); m=re.search(r'^// for: (.*)$',src,re.M)
        a=int(m.group(1).split()[0],16)
        if a in done or a in seen or '//BODY' not in src: continue
        seen.add(a)
        f=re.search(r'^// flags: (.*)$',src,re.M); base=(f.group(1) if f else '-O2' if GAME(src) else HK).split()
        vs=expand(re.sub(r'^// for: .*\n','',src,flags=re.M),600)
        tx={i:subst(v.replace('//BODY\n',''),a) for i,v in enumerate(vs)}
        al=aliases(tx[0]); res=compile_texts(tx,base); rk=[]
        for i,r in res.items():
            if not isinstance(r,str): rk.append((score(Object(r),a,al)[2],i))
        rk.sort()
        if not rk or rk[0][0]>MAX: continue
        if rk[0][0]==0: print('%08x 0 base %s'%(a,p),flush=True); continue
        top=[]; last=set()
        for s,i in rk:                      # different objects only
            k=(round(s,4),)
            if k in last: continue
            last.add(k); top.append(i)
            if len(top)>=4: break
        def sweep(fl):
            tt={(i,x):tx[i] for i in top for x in fl}
            rr=compile_texts(tt,{k:base+k[1].split() for k in tt}); out=[]
            for k,r in rr.items():
                if not isinstance(r,str): out.append((score(Object(r),a,al)[2],k[1],k[0]))
            return sorted(out)
        o1=sweep([x for x in FL if x not in base])
        best=o1[0]
        if best[0]>0 :
            h=[]
            for s,x,i in o1:
                if s<rk[0][0]-1e-6 and x not in h: h.append(x)
            if h: 
                o2=sweep([x+' '+y for x in h[:2] for y in FL if y!=x]); best=min(best,o2[0])
        if best[0]==0 or best[0]<rk[0][0]-1e-6: print('%08x %.3f -> %.3f %s [%d] %s'%(a,rk[0][0],best[0],best[1],best[2],p),flush=True)
        if best[0]==0:
            v=vs[best[2]]; v=re.sub(r'^// flags: .*\n','',v,flags=re.M)
            os.makedirs('build/try/flagged',exist_ok=True)
            Path('build/try/flagged/%08x.cpp'%a).write_text('// for: %08x\n// flags: %s %s\n'%(a,' '.join(base),best[1])+v)
    except Exception as e: print(p,'!',repr(e)[:100],flush=True)
print('END')
