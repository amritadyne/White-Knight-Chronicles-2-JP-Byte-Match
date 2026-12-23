# verify.py OUT.pkl IN.pkl...: merge, keep what compiles to the original alone, with the current header
import sys,pickle; sys.path.insert(0,'tools')
from beam import *
from check import reloc_masks
from beam import _score
R.init() if hasattr(R,'init') else None
P._worker_init()
orig=Original(); F_=load_functions(); D={}
for f in sys.argv[2:]:
    for a,x in pickle.load(open(f,'rb')).items(): D.setdefault(a,[]).append(x)
print(len(D)); good={}
fix=lambda t: t.replace('extern "C" {','#include "wkc2_ppu.h"\nextern "C" {',1) if 'vsplat(' in t or '__fsqrt' in t else t
todo=[(a,i,x) for a,l in D.items() for i,x in enumerate(l)]
for k in range(0,len(todo),200):
    T={}
    for a,i,(d,c,cs) in todo[k:k+200]:
        if ('vsplat(' in c or '__fs' in c) and not any('wkc2_ppu' in y for y in d): d=['#include "wkc2_ppu.h"']+list(d); D[a][i]=(d,c,cs)
        T[a,i]=file_text([],cs,[(a,d,c)])
    for (a,i),r in compile_texts(T,{q:P.flags_at(q[0]) for q in T}).items():
        if isinstance(r,str): continue
        ob=Object(r)
        for n,sec,st,sz in ob.functions():
            if n.endswith('fn_%08x'%a) and R.score(ob.section_bytes(sec)[st:st+sz],orig.read(a,F_[a]),reloc_masks(ob,sec,st,sz))[2] and a not in good: good[a]=D[a][i]
print(len(good),'good; bad:',' '.join('%08x'%a for a in sorted(D) if a not in good)[:900])
pickle.dump(good,open(sys.argv[1],'wb'))
