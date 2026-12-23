# mass.py I N OUT FORM MAXSIZE [LO-HI]: one form on the raw lifts of all unmatched functions, batched; reports drops below the best known score
import sys,re,pickle; sys.path.insert(0,'tools')
from beam import *
import beam
S='/tmp/claude-0/s/551377546439/scratchpad/'; I,N=int(sys.argv[1]),int(sys.argv[2]); OUT,form,MX=sys.argv[3],sys.argv[4],int(sys.argv[5])
lo,hi=[int(x,16) for x in (sys.argv[6] if len(sys.argv)>6 else '0-bd0000').split('-')]
F_=load_functions(); o=Original(); m={int(l[:8],16) for l in open('/home/user/land/build/check_base4.log') if re.search(r'\bMATCH\b',l)}
best={int(l.split()[0],16):int(l.split()[2]) for l in open(S+'rk1')}
L=sorted((z,a) for a,z in F_.items() if a not in m and z<=MX and z%4==0 and lo<=a<hi)[I::N]
P._worker_init(); beam._W.update(P._W); fns=[getattr(F,f,None) or getattr(P,f) for f in form.split(',')]; import os; CF=S+f'lifts_{I}_{N}_{MX}_{lo:x}.pkl'; LC=pickle.load(open(CF,'rb')) if os.path.exists(CF) else {}; LN=not LC; win={}; near={}; n=g=0
def flush(T,M):
    global g
    r=compile_texts(T,{k:P.flags_at(M[k][0]) for k in T}); B={}
    for k,x in r.items():
        a=M[k][0]
        if isinstance(x,str): continue
        v=beam._score((k,x,a))[1][0]
        if a not in B or v<B[a][0]: B[a]=(v,k)
    for a,(v,k) in sorted(B.items()):
        b=best.get(a,1<<20); b=1<<20 if b<0 else b
        near[a]=(v,(form,)+M[k][1:])
        if v<b: g+=1; print('%08x %d %s -> %d'%(a,F_[a],b,v),flush=True)
        if v==0: win[a]=M[k][1:]
T,M={},{}
for z,a in L:
    if LN:
        try: LC[a]=[v[1:4] for v in beam._lifted(a)[1][:2]]
        except Exception: LC[a]=[]
    vs=LC.get(a)
    if not vs: continue
    n+=1
    for v in vs[:2]:
        for x in [y for fn in fns for y in beam._apply(fn,*v,a)[:6]]:
            k=str(len(T)); T[k]=file_text([],x[2],[(a,x[0],x[1])]); M[k]=(a,*x)
    if len(T)>=300: flush(T,M); T,M={},{}; pickle.dump(win,open(OUT,'wb')); pickle.dump(near,open(OUT[:-4]+'.near','wb'))
if T: flush(T,M)
if LN: pickle.dump(LC,open(CF,'wb'))
pickle.dump(win,open(OUT,'wb')); pickle.dump(near,open(OUT[:-4]+'.near','wb')); print('lifted',n,'of',len(L),'better',g,'match',len(win))
