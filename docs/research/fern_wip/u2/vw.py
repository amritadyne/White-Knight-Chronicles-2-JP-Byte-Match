import sys,os,random,itertools,re;S=os.environ['S']
import bat; from swd import *; from multiprocessing.pool import ThreadPool
s=open(S+'/i3.cpp').read(); T=bat.target('00c38a88'); O='  const T* pw_ = w.p; T* pw = (T*)pw_;\n'; assert O in s
PW=['  T* const pc = w.p; T* pw = pc;\n','  T* pw = w.p; T* const pc = pw;\n','  T* const pc = base(w); T* pw = (T*)pc;\n','  T* pw = base(w); const T* const pc = pw;\n','  const T* const pc = w.p; T* pw = (T*)pc;\n','  T* pc = w.p; T* pw; pw = (T*)(const T*)pc;\n','  const T* pc = w.p; T* pw = (T*)pc;\n']
i=s.index('::insert_n('); H,B=s[:i],s[i:].replace(O,'@@\n')
toks=re.split(r'(\bpw\b|\bbase\(w\)|\bw\.p\b)',B); idx=[k for k,t in enumerate(toks) if t in('pw','base(w)','w.p')]; print(len(idx),[toks[k] for k in idx])
rnd=random.Random(int(sys.argv[2])); X=['pw','w.p','(T*)pc','base(w)']
cur=[0]+[{'pw':0,'w.p':1,'base(w)':3}[toks[k]] for k in idx]
def mk(c):
    t=list(toks)
    for k,v in zip(idx,c[1:]): t[k]=X[v]
    return H+''.join(t).replace('@@\n',PW[c[0]])
def ev(a):
    k,c=a; r=compf('8insert_nE',k,mk(c),['-O2']); return (bat.sc(T,r[1])+(len(r[1])!=533)*3 if r!='x' else 9999),c
import time; t0=time.time(); best=(9999,cur); seen=set(); P=ThreadPool(4)
L=[(i,[p]+cur[1:]) for i,p in enumerate(range(len(PW)))]
while time.time()-t0<float(sys.argv[1]):
    for r in P.map(ev,L):
        if r[0]<best[0] or (r[0]==best[0] and rnd.random()<.5):
            if r[0]<best[0]: print(r,flush=True)
            best=r
    if best[0]==0: break
    L=[]
    while len(L)<8:
        c=list(best[1])
        for k in rnd.sample(range(len(c)),rnd.choice((1,2,3,4))): c[k]=rnd.randrange(len(PW) if k==0 else 4)
        if tuple(c) not in seen: seen.add(tuple(c)); L.append((len(L),c))
print(len(seen),best); open(S+'/i4.cpp','w').write(mk(best[1])); print(ERR[:1])
