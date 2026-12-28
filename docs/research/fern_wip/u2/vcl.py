from vax import *
import time,re,difflib
T=bat.target('00c38a88'); secs,seed=float(sys.argv[1]),int(sys.argv[2]); rnd=random.Random(seed)
def nr(t): return [re.sub(r'\br([4-9]|[12]\d|3[01])\b','r',re.sub(r'-?\d+\(r1\)','(r1)',x)) for x in t]
NT=nr(T)
def sc(o):
    N=nr(o); d=sum(max(b-a,f-e) for g,a,b,e,f in difflib.SequenceMatcher(None,NT,N,autojunk=False).get_opcodes() if g!='equal')
    return d*20+bat.sc(T,o)/10.0
seen={}
def ev(a):
    k,c=a; key=tuple(sorted(c.items()))
    if key in seen: return seen[key],c
    try: r=compf('8insert_nE',k,ins(c),['-O2']); v=sc(r[1]) if r!='x' else 99999
    except Exception as e: v=99998; ERR.append(repr(e))
    seen[key]=v; return v,c
ks=list(AX); best=(1e9,None); t0=time.time(); P=ThreadPool(3)
B0=dict((k,0) for k in ks); B0.update(eval(os.environ.get('ST','{}'))); B=ev((0,B0)); print('base',B[0],ERR[:1])
while time.time()-t0<secs:
    L=[]
    for i in range(6):
        c=dict(B[1])
        for k in rnd.sample(ks,rnd.choice((1,1,2,2,3))): c[k]=rnd.randrange(len(AX[k]))
        L.append((i,c))
    r=min(P.map(ev,L),key=lambda x:x[0])
    if r[0]<=B[0]:
        if r[0]<B[0]: print(round(r[0],1),{k:v for k,v in r[1].items() if v},flush=True)
        B=r
print(len(seen),B[0]); open(S+'/vcl.cpp','w').write(ins(B[1])); print(ERR[:2])
