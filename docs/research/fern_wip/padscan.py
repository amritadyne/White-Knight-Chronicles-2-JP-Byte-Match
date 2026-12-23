# padscan.py OUT.pkl: near misses whose only differences are swapped operands, from beam's .near files and build/try
import sys,re,glob,pickle,struct; sys.path.insert(0,'tools'); from beam import *
S='/tmp/claude-0/s/551377546439/scratchpad/'
F=load_functions(); o=Original()
m={int(l[:8],16) for l in open('build/check.log') if re.search(r'\bMATCH\b',l)}
T={}
for f in glob.glob('build/beam/*.near'):
    try: near=pickle.load(open(f,'rb'))
    except Exception as e: print(f,e); continue
    for a,(sc,x) in near.items():
        if a in m or a not in F: continue
        try: t=file_text([],x[3],[(a,x[1],x[2])])
        except Exception: continue
        T.setdefault((a,t),sc)
print('near',len(T))
for f in glob.glob('build/try/*/*.cpp')+glob.glob('build/try/*.cpp'):
    q=re.search(r'(?:^|_)([0-9a-f]{8})(?:_|\.)',f.split('/')[-1])
    if not q: continue
    a=int(q[1],16)
    if a in m or a not in F: continue
    t=open(f,errors='replace').read()
    if '#include "wkc2.h"' in t: T.setdefault((a,t),None)
print('all',len(T),len({a for a,t in T}))
COMM={266,28,444,316,235,40}
def canon(w,i,lab):
    op=w>>26
    if op==31:
        xo=(w>>1)&0x3ff; ra=(w>>16)&31; rb=(w>>11)&31; rt=(w>>21)&31
        if xo in(0,32): return ('cmp',xo,rt,tuple(sorted((ra,rb)))),(xo,rt,ra>rb)
        if (xo&0x1ff) in (266,235,233,75,11,9): return ('c3',xo,w&1,rt,tuple(sorted((ra,rb)))),None
        if xo in (28,444,316,476,284): return ('l3',xo,w&1,ra,tuple(sorted((rt,rb)))),None
    if op==16:
        bo=(w>>21)&31; bi=(w>>16)&31
        return ('bc',bi>>2,w&0xfffc),(bo,bi&3)
    if op in(59,63) and (w>>1)&31 in(21,): 
        return ('f',op,w&1,(w>>21)&31,tuple(sorted(((w>>16)&31,(w>>11)&31)))),None
    return w,None
def swaponly(b,orig,mask):
    """True when the two differ only by swapped operands (a swapped compare flips its branches)"""
    if len(b)!=len(orig): return False
    n=len(b)//4; A=struct.unpack(f'>{n}I',b); B=struct.unpack(f'>{n}I',orig); M=mask
    d=0
    for i in range(n):
        x,y=A[i],B[i]
        if x==y: continue
        mk=M[i] if i<len(M) else 0
        if (x|mk)==(y|mk): continue
        cx,_=canon(x,i,0); cy,_=canon(y,i,0)
        if cx!=cy: return False
        d+=1
    return d
K=list(T); res={}; best={}
import time; t0=time.time()
for c in range(0,len(K),600):
    ks=K[c:c+600]; r=compile_texts({str(i):k[1] for i,k in enumerate(ks)},{str(i):P.flags_at(k[0]) for i,k in enumerate(ks)})
    for i,x in r.items():
        if isinstance(x,str): continue
        A,t=ks[int(i)]; ob=Object(x)
        for nm,sec,st,sz in ob.functions():
            if nm==f'.fn_{A:08x}':
                b=ob.section_bytes(sec)[st:st+sz]; g=o.read(A,F[A]); rm=reloc_masks(ob,sec,st,sz)
                v=R.score(b,g,rm)
                if v[2]: res[A]=(0,0,t); continue
                try: mm=[rm.get(j*4,(0,))[0] for j in range(sz//4)]
                except Exception as e: mm=[0]*(sz//4)
                d=swaponly(b,g,mm)
                if d and (A not in res or res[A][0]>v[0]): res[A]=(v[0],d,t)
                if A not in best or best[A][0]>v[0]: best[A]=(v[0],t)
    print(c+len(ks),len(K),len(res),sum(1 for v in best.values() if v[0]<=16),int(time.time()-t0),flush=True)
    pickle.dump((res,best),open(sys.argv[1],'wb'))
