# hdr.py ADDR...: search header spellings against several drafts at once
import sys,itertools,random,time
from concurrent.futures import ThreadPoolExecutor
exec(open('/tmp/claude-0/h1316.py').read().split("b=nb('004330d8'")[0])
if "sc" not in globals():
    exec(open("/tmp/claude-0/h1516.py").read().split("def srch")[0])
E1="    bool ok() const { return p != 0; } void cl() { *this = Rf(); } void cl2() { if (p) *this = Rf(); } bool operator==(const Rf& o) const { return p == o.p; } bool operator!=(const Rf& o) const { return p != o.p; }\n"
D={}
D['arr']=['~RAr() { if (p) { fn_00bc3750(p); p = 0; } }','void rel() { if (p) { fn_00bc3750(p); p = 0; } } ~RAr() { rel(); }','~RAr() { if (p != 0) { fn_00bc3750(p); p = 0; } }']
D['it']=['struct RIt { int k; RAr a; };','struct RIt { int k; RAr a; ~RIt() {} };']
D['bdt']=['','    ~RBk() {}\n']
D['base']=['struct RBs { ~RBs() {} };','struct RBs { ~RBs() {} int x_() { return 0; } };','struct RBs { int n; ~RBs() {} };']
D['rel']=['int release() { return --*(volatile int*)&n; }','int release() { rf_dec(&n); return rf_get(&n); }','int release() { volatile int* q = &n; return --*q; }','bool release() { return --*(volatile int*)&n == 0; }','void release() { if (--*(volatile int*)&n == 0) delete this; }','int release() { int z = --*(volatile int*)&n; return z; }','bool release() { rf_dec(&n); return rf_get(&n) == 0; }']
D['add']=['void addref() { rf_inc(&n); rf_get(&n); }','int addref() { return ++*(volatile int*)&n; }','void addref() { ++*(volatile int*)&n; }']
D['del']=['void operator delete(void* p, __SIZE_TYPE__ k) { fn_000f3500(0, p, k); }','void operator delete(void* p) { fn_000f3500(0, p, 4 + 8 * N); }']
D['free']=['if (p) { @if delete p; p = 0; }','if (p) { RBk<N>* q = p; @qif delete q; p = 0; }','if (p != 0) { @if { delete p; } p = 0; }']
D['ctor']=['Rf() { p = 0; }','Rf() : p(0) {}']
D['dt']=['~Rf() { free(); }','~Rf() { @F }']
D['as']=['if (this != &o) { free(); p = o.p; if (p) p->addref(); }','if (this != &o) { free(); p = o.p; if (p != 0) p->addref(); }','if (this != &o) { @F p = o.p; if (p) p->addref(); }','if (this != &o) { free(); RBk<N>* z = o.p; p = z; if (z) z->addref(); }','if (&o != this) { free(); p = o.p; if (p) p->addref(); }','if (this == &o) return *this; free(); p = o.p; if (p) p->addref();']
D['free']+=['if (!p) return; @if delete p; p = 0;','if (p == 0) return; @if { delete p; } p = 0;']
D['as']+=['if (this == &o) return *this; free(); p = o.p; if (p) p->addref();','if (this != &o) { free(); p = o.p; if (!p) return *this; p->addref(); }']
D['cc']=['p = o.p; if (p) p->addref();','p = o.p; if (!p) return; p->addref();','p = 0; if (o.p) { p = o.p; p->addref(); }','p = 0; *this = o;']
D['arr']+=['~RAr() { if (!p) return; fn_00bc3750(p); p = 0; }']
K=list(D)
def mk(c):
    v={k:D[k][i] for k,i in zip(K,c)}
    r=v['rel']
    if r.startswith('bool'): f1,f2='if (p->release())','if (q->release())'
    elif r.startswith('void'): f1,f2='p->release();','q->release();'
    else: f1,f2='if (p->release() == 0)','if (q->release() == 0)'
    F=v['free'].replace('@if',f1).replace('@qif',f2)
    if r.startswith('void'): F=F.replace('; delete p;',';').replace('; delete q;',';').replace('; { delete p; }',';')
    bn='struct RBs { int n;' in v['base']
    return v['base']+'\nstruct RAr { void* p; '+v['arr']+' };\n'+v['it']+'''
static inline void rf_dec(volatile int* n) { --*n; }
static inline void rf_inc(volatile int* n) { ++*n; }
static inline int rf_get(volatile int* n) { return *n; }
template <int N> struct RBk : RBs {
'''+('' if bn else '    int n;\n')+'    RIt e[N];\n    '+v['del']+'\n'+v['bdt']+'    '+v['rel']+'\n    '+v['add']+'\n};\ntemplate <int N> struct Rf {\n    RBk<N>* p;\n    void free() { '+F+' }\n'+E1+'    '+v['ctor']+'\n    Rf(const Rf& o) { '+v['cc']+' }\n    '+v['dt'].replace('@F',F)+'\n    Rf& operator=(const Rf& o) {\n        '+v['as'].replace('@F',F)+'\n        return *this;\n    }\n};\n'
if __name__=='__main__':
    ads=[a for a in sys.argv[2:]]; T=float(sys.argv[1]); B=[]
    for ad in ads:
        s=open('build/heron/uk/%s.cpp'%ad).read(); j=s.index('struct RBs'); k=s.index('typedef Rf<2> R20;')
        B.append((s[:j],s[k:]))
    def ev(c):
        h=mk(c); return tuple(sc(a+h+b) for a,b in B)
    seen={}; best=None; t0=time.time()
    cur=tuple(0 for _ in K); pool=[cur]
    def nb1(c):
        return [c[:i]+(j,)+c[i+1:] for i,k in enumerate(K) for j in range(len(D[k])) if j!=c[i]]
    while time.time()-t0<T:
        C=[c for c in pool if c not in seen]
        if not C: C=[tuple(random.randrange(len(D[k])) for k in K) for _ in range(12)]
        with ThreadPoolExecutor(4) as ex:
            for i in range(0,len(C),12):
                for c,r in zip(C[i:i+12],ex.map(ev,C[i:i+12])): seen[c]=r
                if time.time()-t0>T: break
        o=sorted((sum(r),r,c) for c,r in seen.items())
        if best is None or o[0][0]<best[0]: best=o[0]; print(best,flush=True); open('/tmp/claude-0/hdr_best.h','w').write(mk(best[2]))
        if best[0]==0: break
        pool=[c for x in o[:3] for c in nb1(x[2]) if c not in seen]
        random.shuffle(pool); pool=pool[:24]
    for x in o[:6]: print(x)
    for i,ad in enumerate(ads):
        z=min((r[i],c) for c,r in seen.items()); print(ad,z)
        if z[0]==0 or z[0]<seen.get(cur,(999,)*len(ads))[i]:
            open('build/heron/uk/%s.cpp'%ad,'w').write(B[i][0]+mk(z[1])+B[i][1])
