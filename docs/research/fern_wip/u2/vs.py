import sys,os,random,time;AD=sys.argv[1];SECS=float(sys.argv[2]);SEED=int(sys.argv[3]);NM=sys.argv[4]
sys.argv=['x','1','1']
from vpd import *
B=dict((k,0) for k in AX);B.update({'ufn': 2, 'uc': 5, 'des': 1, 'fil': 2, 'cb': 2, 'grow': 3, 'mid': 2, 'site': 702, 'pwd': 3, 'old': 1, 'con': 1, 'd1': 1}); B.update(eval(os.environ.get('ST','{}')))
B['un']=0;B['pq']=1;B['x1']=0;B['x2']=0;B['cp']=B['ss']=B['mm']=B['ov']=0;B.update(eval(os.environ.get('ST','{}')))
UN=['T* p; u32 u;','u32 u; T* p;','const T* p; u32 u;']
PQ=[None,'  T* pw = w.p;\n','  T* const pw = w.p;\n','  const T* pw_ = w.p; T* pw = (T*)pw_;\n','  T* pw = base(w);\n']
O='  const T* pw_ = w.p; T* pw = (T*)pw_;\n'
X2=[0,'{ T* const p1 = p; p = ufill(p1, n, tmp); }','{ T* p1 = p; ufilln(p1, n, tmp); p = p1 + n; }','ufilln(p, n, tmp); p += n;','p = ufillw(p, n, tmp);','{ T* const p1 = p; ufilln(p1, n, tmp); p = p1 + n; }','{ const u32 m = n; T* const p1 = p; p = ufill(p1, m, tmp); }','{ T* const p1 = p; T* const p2 = p1 + n; ufilln(p1, n, tmp); p = p2; }','{ T* const p1 = p; p = ufillw(p1, n, tmp); }']
CP=[None,'u32 capacity() const { return f ? e - f : 0; }','u32 capacity() const { if (f == 0) return 0; return e - f; }','u32 capacity() const { u32 r; if (f == 0) r = 0; else r = e - f; return r; }','u32 capacity() const { const T* q = f; return q == 0 ? 0 : e - q; }']
SZ=[None,'u32 size() const { return f ? l - f : 0; }','u32 size() const { if (f == 0) return 0; return l - f; }','u32 size() const { u32 r; if (f == 0) r = 0; else r = l - f; return r; }','u32 size() const { const T* q = f; return q == 0 ? 0 : l - q; }']
MX=[None,'u32 max_size() const { return (u32)-1 / sizeof(T); }','u32 max_size() const { const u32 n = (u32)-1 / sizeof(T); return n > 0 ? n : 1; }']
CC0='  u32 capacity() const { return f == 0 ? 0 : e - f; }';SS0='  u32 size() const { return f == 0 ? 0 : l - f; }';MM0='  u32 max_size() const { u32 n = (u32)-1 / sizeof(T); return 0 < n ? n : 1; }'
OV=['T* const nv = allocate(cap); T* p = nv;','T* nv = allocate(cap); T* const n0 = nv; T* p = n0;','T* nv = allocate(cap); T* p; p = nv;','T* p = allocate(cap); T* nv = p;','T* p = allocate(cap); T* const nv = p;','u32 nv_ = (u32)allocate(cap); T* nv = (T*)nv_; T* p = nv;','const T* nv_ = allocate(cap); T* nv = (T*)nv_; T* p = nv;','T* nv = allocate(cap); T* p = (T*)(u32)nv;']
def full(c0):
    c={k:v for k,v in c0.items() if k in AX}
    s=gen(AD,c,'struct %s { u16 a[2]; };') if AD!='00c38a88' else ins(c)
    s=s.replace('struct Ic { T* p;','struct Ic { union { %s };'%UN[c0['un']])
    if PQ[c0['pq']] and O in s: s=s.replace(O,PQ[c0['pq']])
    if c0['cp']: assert CC0 in s; s=s.replace(CC0,'  '+CP[c0['cp']])
    if c0['ss']: assert SS0 in s; s=s.replace(SS0,'  '+SZ[c0['ss']])
    if c0['mm']: assert MM0 in s; s=s.replace(MM0,'  '+MX[c0['mm']])
    if c0['ov']: s=s.replace('T* nv = allocate(cap); T* p = nv;',OV[c0['ov']-1])
    if c0['x1']:
        s=s.replace('  GV_AI static void ufilln(','  GV_AI static void destroyx(T* a, T* b) { for (; a != b; ++a) a->~T(); }\n  GV_AI static void ufilln(',1)
        s=re.sub(r'destroy\((\w+\(w\)|w\.p|pw) \+ n, l \+ n\)',r'destroyx(\1 + n, l + n)',s)
    if c0['x2'] in (4,8): s=s.replace('  GV_AI static void fill(','  GV_AI static T* ufillw(T* p, u32 n, const T& v) { return ufill(p, n, v); }\n  GV_AI static void fill(',1)
    if c0['x2']: s=s.replace('p = ufill(p, n, tmp);',X2[c0['x2']])
    return s
T=bat.target(AD)
def ev(t):
    i,c=t
    try: r=compf('8insert_nE',i,full(c),['-O2'])
    except Exception as e: return 9999,c
    return (bat.sc(T,r[1])+3*abs(len(r[1])-len(T)) if r!='x' else 9999),c
P=ThreadPool(int(os.environ.get("NT","4")));rnd=random.Random(SEED);t0=time.time()
AX2=dict((k,len(v)) for k,v in AX.items());AX2['site']=0;AX2['un']=3;AX2['pq']=5;AX2['x1']=2;AX2['x2']=9;AX2.update(cp=5,ss=5,mm=3,ov=9)
NS=len(re.findall('x',''));
L=[(i,dict(B,pq=p,un=u)) for i,(p,u) in enumerate((p,u) for p in range(5) for u in (0,1))]
best=(9999,B);seen=set()
def rs():
    v=AX['site']; return rnd.randrange(4096)
while time.time()-t0<SECS and best[0]>0:
    for r in P.map(ev,L):
        if r[0]<=best[0]:
            if r[0]<best[0]: print(r[0],{k:v for k,v in r[1].items() if v},flush=True)
            best=r
    L=[]
    while len(L)<12:
        c=dict(best[1])
        for k in rnd.sample(list(AX2),rnd.choice(eval(os.environ.get('MV','(1,1,2,3)')))): c[k]=(c[k]^(1<<rnd.randrange(12)) if rnd.random()<.7 else rs()) if k=='site' else rnd.randrange(AX2[k])
        t=tuple(c.items())
        if t not in seen: seen.add(t);L.append((len(L),c))
print(len(seen),best[0]); open(S+'/%s.cpp'%NM,'w').write(full(best[1]))
