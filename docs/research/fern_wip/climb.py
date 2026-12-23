# climb.py ADDR GEN.py OUT.cpp [MINUTES]: hill climb over the choices a generator makes. GEN.py defines gen(R) -> text, R(options) picks one.
import sys,time,random,os; sys.path.insert(0,'tools')
os.environ.setdefault('WKC2_JOBS','2')
from beam import *
A=int(sys.argv[1],16); ns={}; exec(open(sys.argv[2]).read(),ns); gen=ns['gen']; OUT=sys.argv[3]; END=time.time()+60*float(sys.argv[4] if len(sys.argv)>4 else 30)
o=Original(); F=load_functions(); orig=o.read(A,F[A]); rng=random.Random(int(time.time()))
def run(tr):
    used=[]
    def R(opts):
        opts=list(opts); i=tr[len(used)]%len(opts) if len(used)<len(tr) and tr[len(used)] is not None else rng.randrange(len(opts)); used.append(i); return opts[i]
    return gen(R),used
def scores(T):
    r=compile_texts(T,{k:P.flags_at(A) for k in T},remember=False) if 'remember' in compile_texts.__code__.co_varnames else compile_texts(T,{k:P.flags_at(A) for k in T}); L={}
    for k,x in r.items():
        L[k]=9e8
        if isinstance(x,str): continue
        ob=Object(x)
        for n,sec,st,sz in ob.functions():
            if n==f'.fn_{A:08x}':
                v=R_.score(ob.section_bytes(sec)[st:st+sz],orig,reloc_masks(ob,sec,st,sz)); L[k]=0 if v[2] else v[0]
    return L
R_=R
import pickle
pop=[]; seen=set(); best=9e9; N=int(os.environ.get('N','160')); ST=OUT+'.pkl'; src=open(sys.argv[2]).read()
if os.path.exists(ST):
    try:
        pop,seen,best,s0=pickle.load(open(ST,'rb'))
        if s0!=src:  # generator changed: rescore the old choices as seeds
            T={str(i):run(p[1])[0] for i,p in enumerate(pop[:40])}; U={str(i):run(p[1])[1] for i,p in enumerate(pop[:40])}
            pop=[(s,U[k],T[k]) for k,s in scores(T).items()]; pop.sort(key=lambda x:x[0]); best=pop[0][0]
    except Exception as e: print('state',e)
    if best==0: END=0
while time.time()<END:
    T={};U={}
    tries=0
    while len(T)<N and tries<5000:
        tries+=1
        if not pop or rng.random()<0.15: tr=[]
        else:
            tr=list(rng.choice(pop)[1])
            if rng.random()<0.25: q=rng.choice(pop)[1]; c=rng.randrange(len(tr)); tr=tr[:c]+list(q[c:])
            for _ in range(rng.choice((1,1,2,3,5))): tr[rng.randrange(len(tr))]=None
        t,u=run(tr)
        if t in seen: continue
        seen.add(t); T[str(len(T))]=t; U[str(len(T)-1)]=u
    if not T: break
    for k,s in scores(T).items(): pop.append((s,U[k],T[k]))
    pop.sort(key=lambda x:x[0]); 
    div=[];cnt={}
    for p in pop:
        cnt[p[0]]=cnt.get(p[0],0)+1
        if cnt[p[0]]<=12: div.append(p)
    pop=div[:60]
    if pop[0][0]<best:
        best=pop[0][0]; open(OUT,'w').write(pop[0][2]); print(int(best),len(seen),flush=True)
        if best==0: break
pickle.dump((pop,seen,best,src),open(ST,'wb'))
print('end',best,len(seen))
