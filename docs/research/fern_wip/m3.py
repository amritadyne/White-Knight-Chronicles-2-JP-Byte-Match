import l3; from l3 import *
import l8,l9,m2,random,sys
from l7 import tm
from pure import pure
x='00b0ca50'
Dt=['char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); n = 0; p = 0;','if (p && n) fn_00b2e380(p, n); n = 0; p = 0;','rl(p, n); p = 0; n = 0;','clr();','if (p) { if (n) fn_00b2e380(p, n); } n = 0; p = 0;','if (p == 0 || n == 0) return; fn_00b2e380(p, n);','if (p && n) fn_00b2e380(p, n); p = 0; n = 0;']
NF=dict(m2.FF); NF.update(l8.NF)
NF['x']='It find(const Bf& k) { It w(lb(k)); if (w != en()) { if (!lt(k.p, w.p->k.p)) return w; } return en(); }'
NF['y']='It find(const Bf& k) { It w(lb(k)); if (w == en() || lt(k.p, w.p->k.p)) w = en(); return w; }'
NF['z']='It find(const Bf& k) { It w(lb(k)); if (w == en()) return en(); if (lt(k.p, w.p->k.p)) return en(); return w; }'
Is=dict(m2.Is); Is['l']=l8.I.replace('EQ','p == o.p').replace('Nd* nd()','bool operator!=(const It& o) const { return p != o.p; } Nd* nd()'); Is['m']=l8.I.replace('EQ','o.p == p').replace('Nd* nd()','bool operator!=(const It& o) const { return !(*this == o); } Nd* nd()')
G=dict(m2.G); G['T']='Bf k(s); It w = find(k); if (w == en()) return 0; return w.p->v;'; G['U']='return ex(find(Bf(s)));'; G['V']='It w = find(s); if (w == en()) return 0; return w.p->v;'; G['W']='const It& w = find(Bf(s)); if (w == en()) return 0; return w.p->v;'
def build(c,i,f,g,d,b,t):
    l3.FI['z']=Is[i]+NF[f]+(' It fs(const char* s) { return find(Bf(s)); }' if g=='R' else ' Rx* ex(const It& w) { if (w == en()) return 0; return w.p->v; }' if g=='U' else '')
    s=mk(x,c,'z','0','C')
    s=re.sub(r'Rx\* gt\(const char\* s\) \{.*?\} \};',lambda m:'Rx* gt(const char* s) { '+G[g]+' } };',s)
    if b=='a': s=re.sub(r'struct Bf \{.*?\n',lambda m:BFS['a'].replace('DT',Dt[0]),s,count=1)
    s=s.replace(Dt[0],Dt[d])
    if d==2: s=s.replace('struct Bf {','static inline void rl(void* q, u32 m) { if (q && m) fn_00b2e380(q, m); }\nstruct Bf {',1) if b!='a' else s.replace('struct Al {','static inline void rl(void* q, u32 m) { if (q && m) fn_00b2e380(q, m); }\nstruct Al {',1)
    if d==3: s=s.replace('~Bf() {','void clr() { if (p && n) fn_00b2e380(p, n); n = 0; p = 0; } ~Bf() {')
    s=pure(tm(s,3 if t else 2))
    if t==2:
        from tr1 import tbf
        s=tbf(s) or s
    return s
dims=[list(range(len(l3.LT))),list(Is),list(NF),list(G),list(range(7)),['d','a'],[0,1,2]]
if __name__=='__main__':
    import sweep,time
    from concurrent.futures import ThreadPoolExecutor
    flags(['-O3']); rnd=random.Random(int(sys.argv[1])); T=time.time()+float(sys.argv[2])
    seen={}; cur=[1,'b','4','S',0,'d',1]
    def ev(ps):
        ps=[p for p in ps if tuple(p) not in seen]; 
        with ThreadPoolExecutor(3) as P: r=list(P.map(sweep.one,[(x,300+i,'',build(*p)) for i,p in enumerate(ps)]))
        for p,q in zip(ps,r): seen[tuple(p)]=q[0]
    ev([cur]); best=seen[tuple(cur)]
    while time.time()<T and best:
        ps=[]
        for _ in range(24):
            q=list(cur if rnd.random()<.8 else rnd.choice(sorted(seen,key=seen.get)[:12]))
            for _ in range(rnd.choice((1,1,2,3))):
                j=rnd.randrange(7); q[j]=rnd.choice(dims[j])
            ps.append(q)
        ev(ps); b=min(seen,key=seen.get)
        if seen[b]<best: best=seen[b]; cur=list(b); print(best,cur,flush=True)
    print(len(seen),best,sorted(seen.items(),key=lambda z:z[1])[:6])
