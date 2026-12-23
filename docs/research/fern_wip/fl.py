# fl.py FILE NAME: score one variant under many flag sets
import sys,re; sys.path.insert(0,'tools'); sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad')
import permute as P, randperm as R
from common import *
from check import reloc_masks
from pathlib import Path
name=sys.argv[2]; a=int(name[-8:],16); o=Original(); F=load_functions(); th=o.read(a,F[a])
print('unit flags',P.flags_at(a))
base=[f for f in (P.flags_at(a) or '').split()] if isinstance(P.flags_at(a),str) else list(P.flags_at(a) or [])
opts=(open(sys.argv[3]).read().split('\n')[:-1] if len(sys.argv)>3 else ['','-O1','-O2','-O3','-Os','-O2 -fno-schedule-insns','-O2 -fno-schedule-insns2','-O2 -fno-strict-aliasing','-O3 -fno-strict-aliasing','-O2 -fexceptions','-O2 -fno-exceptions','-O2 -mno-sched-prolog','-O2 -fno-gcse','-O2 -fno-delayed-branch','-O2 -fomit-frame-pointer','-O2 -g','-O3 -g','-O2 -mcpu=970','-O2 -mtune=power4','-O2 -fno-regmove','-O2 -fno-tree-pre','-O2 -fno-peephole2','-O2 -fno-rename-registers','-O2 -frename-registers','-O2 -fsched-spec-load','-O2 -mminimal-toc','-O2 -fno-optimize-sibling-calls','-O2 -ffast-math','-O2 -funroll-loops','-O2 -fno-threadsafe-statics','-O2 -fno-tree-ter','-O2 -fno-toplevel-reorder', '-O2 -fno-unit-at-a-time','-O1 -fschedule-insns2','-O2 -fno-cse-follow-jumps','-O2 -fno-tree-sra'])
t=open(sys.argv[1]).read(); T={}; fl={}
for i,x in enumerate(opts):
    p=Path(f'build/try/fl/{i}.cpp').resolve(); T[p]=t; fl[p]=tuple(base+x.split()) if x else P.flags_at(a)
res=P.compile_texts(T,fl)
for p,r in sorted(res.items(),key=lambda x:int(x[0].stem)):
    if isinstance(r,str): print(opts[int(p.stem)],'ERR',r[:80].replace('\n',' ')); continue
    ob=Object(r)
    for n,sec,st,sz in ob.functions():
        if n=='.'+name: print(R.score(ob.section_bytes(sec)[st:st+sz],th,reloc_masks(ob,sec,st,sz)),opts[int(p.stem)])
