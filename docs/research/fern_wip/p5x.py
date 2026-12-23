import p5w; from p5w import *
PW=dict(C); C.clear()
MM='''struct ND { ND* nx; };
struct FL { ND* h; int n; void put(ND* p) { n++; p->nx = h; h = p; } };
struct MM; extern "C" { void fn_00c8f930(MM*, void*, int, int); void fn_00c8e590(void*, int, void*, int); void fn_00cca510(void*); }
struct MM { char z[36]; int lim; char y[40]; FL f[17]; void rel(ND* p, int k, int s) { if (f[k].n < lim) { FL* q = &f[k]; q->put(p); } else fn_00c8e590(this, k + 5, p, s); } };
struct MT { MM* f_0; };
extern __thread MT tls_00bdd1b0_0;
template <class T> struct Hk { T* d; int n; int cap; T& operator[](int i) { return d[i]; } ~Hk() { if (cap >= 0) fn_00c8f930(tls_00bdd1b0_0.f_0, d, (cap & 0x3fffffff) * sizeof(T), 24); } };
struct K { ~K() { fn_00cca510(this); } void operator delete(void* p) { tls_00bdd1b0_0.f_0->rel((ND*)p, 0, 28); } };
struct G { int z[12]; Hk<K*> a; ~G() { Hk<K*>& b = a; for (int i = 0; i < b.n; i++) delete b[i]; b.n = 0; } void operator delete(void* p) { tls_00bdd1b0_0.f_0->rel((ND*)p, 0, 28); } };
struct T { int z[12]; Hk<G*> a; ~T(); };
T::~T() { Hk<G*>& b = a; for (int i = 0; i < b.n; i++) delete b[i]; b.n = 0; }
// as ._ZN1TD1Ev 00cca938
'''
C['00cca938']=[('a',W+MM),('b',W+MM.replace('char z[36]; int lim; char y[40]; FL f[17];','char z[36]; int lim; FL f[17];').replace('k + 5, p','k, p').replace('(ND*)p, 0, 28','(ND*)p, 5, 28'))]
s=PQ['00d522b0'][0][1]; i=s.index('extern "C" int fn_00d522b0')
R='extern "C" int fn_00d45638(Cf*, const vf*, int, int, int);\n'
h=s[:i].replace('extern "C" int fn_00d45638(Cf*, const void*, int, int, int);','extern "C" int fn_00d45638(Cf*, const void*, int, int, int);').replace('int c = cap & 0x3fffffff; if (c < m)','int c = cap & 0x3fffffff; if (c < m)').replace('struct T { int z[2]; Cf* c; };','struct T { int z[2]; Cf* c; };\nstruct Cg : Cf { char z[176]; vf t; };\nstruct T2 { int z[2]; Cg* c; };')
C['00d512d0']=[]; C['00d522b0']=[]
for k,m in enumerate(('v[i] = mk(f[0], f[1], f[2]);','const V4& e = *(V4*)p; v[i] = mk(e.x, e.y, e.z);')):
 for q in ('vf* q = v.n ? v.d : 0;','vf* q = v.b();'):
  C['00d512d0'].append((str(k)+q[-6:],h+'extern "C" int fn_00d512d0(T2* t, Sv* s, const vf* u, Cf* c) { if (s->st == 16) { *(Cf*)t->c = *c; t->c->t = *u; return fn_00d45638(t->c, s->d, s->n, 1, 0); } Hk<vf> v; char* p = s->d; v.ss(s->n); for (int i = 0; i < s->n; i++) { float* f = (float*)p; %s p += s->st; } %s *(Cf*)t->c = *c; t->c->t = *u; return fn_00d45638(t->c, q, v.n, 1, 0); }\n// as .fn_00d512d0 00d512d0\n'%(m,q)))
  C['00d522b0'].append((str(k)+q[-6:],h+'extern "C" int fn_00d522b0(T* t, Sv* s, Cf* c) { if (s->st == 16) { *t->c = *c; return fn_00d45638(t->c, s->d, s->n, 0, 0); } Hk<vf> v; char* p = s->d; v.ss(s->n); for (int i = 0; i < s->n; i++, p += s->st) { float* f = (float*)p; %s } %s *t->c = *c; return fn_00d45638(t->c, q, v.n, 0, 0); }\n// as .fn_00d522b0 00d522b0\n'%(m,q)))
AG='struct Cd { void* s; int k; void* t; const Cd* p; const Cd* rt() const { const Cd* c = this; while (c->p) c = c->p; return c; } };\n'
F('00dd0268',TL+AG+'extern "C" void* fn_00c8f588(void*, int, int);\nstruct In;\nstruct Fi { '+vt(6,'In* mk(const Cd*, const Cd*, void*)')+' int ty() const { return k; } int y[2]; int k; };\nstruct B0 { virtual ~B0(); };\nstruct RO : B0 { u16 size; s16 refs; void* operator new(unsigned int n) { RO* p = (RO*)fn_00c8f588(tls_00bdd1b0_0.f_0, n, 32); p->size = n; return p; } RO() : refs(1) {} virtual ~RO(); };\n'.replace('int y[2]; int k; }','int y[2]; int k; }')+'struct AG : RO { void* m; const Cd* a; const Cd* b; void* i1; void* i2; int k1, k2; AG(const Cd* x, const Cd* y, void* d) : m(d) { a = x->rt(); b = y->rt(); } virtual ~AG(); };\nstruct AH : AG { AH(const Cd* x, const Cd* y, void* c, void* d) : AG(x, y, d) { %s } virtual ~AH(); };\n'.replace('virtual ~AH(); ',''),'void* @(Cd* a, Cd* b, void* c, void* d)','return new AG(a, b, c, d);')
s=C['00dd0268'][0][1]
BD='k1 = ((Fi*)x->s)->k; k2 = ((Fi*)y->s)->k; if (k1 == 29) { i1 = ((Fi*)x->s)->mk(x->rt(), y->rt(), c); } if (k2 == 29) { i2 = ((Fi*)y->s)->mk(y->rt(), x->rt(), c); }'
s=s.replace('%s','').replace('AG(const Cd* x, const Cd* y, void* d) : m(d) { a = x->rt(); b = y->rt(); }','AG(const Cd* x, const Cd* y, void* c, void* d) : m(d) { a = x->rt(); b = y->rt(); '+BD+' }')
i=s.index('struct AH'); j=s.index('extern "C" void* fn_00dd0268'); s=s[:i]+s[j:]
C['00dd0268']=[('a',s)]
if __name__=='__main__':
  for a,it in C.items():
    flags(['-O3'] if a<'00b8b000' or a in O3E else HK)
    if len(sys.argv)>1 and a not in sys.argv[1:]: continue
    try: go(a,it,2,60)
    except Exception as e: print(a,'EXC',str(e)[:200])
