import p6n; from p6n import *
C.clear()
AS=TL+'''extern "C" { void fn_00c8f930(u32, void*, int, int); void* fn_00c8f588(u32, int, int); }
template <class T> struct Hk { T* d; int n; int cap; Hk() : d(0), n(0), cap(0x80000000) {} void operator=(const Hk& o) { if ((cap & 0x3fffffff) < o.n) { if (cap >= 0) fn_00c8f930(tls_00bdd1b0_0.f_0, d, (cap & 0x3fffffff) * sizeof(T), 24); d = (T*)fn_00c8f588(tls_00bdd1b0_0.f_0, o.n * sizeof(T), 24); cap = o.n | (cap & 0x40000000); } n = o.n; cp(d, o.d, n); } static void cp(T* a, const T* b, int n) { for (int i = 0; i < n; i++) a[i] = b[i]; } };
'''
G=AS+'''struct Sh; struct G0; extern "C" void fn_00e03348(void*, void*, const void*);
struct E16 { int a, b; u64 c; };
struct CD { Sh* s; int y[6]; void* f; };
struct G0 { u16 size; s16 refs; int y[2]; CD c; char z[72]; Hk<E16> p; int z1; Hk<void*> a, b; char mo[176]; G0(Sh* s, const void* m) { fn_00e03348(this, s, m); } virtual ~G0(); };
struct G : G0 { Hk<void*> cc; u8 on; G(Sh* s, const void* m) : G0(s, m) { on = 0; } virtual ~G(); virtual G* cl(); };
'''
def clone(sz,b2): return W+G+'G* G::cl() { G* n = new G(c.s, mo); n->c.f = c.f; n->a = a; n->b = b; n->p = p; return n; }\n// as ._ZN1G2clEv 00e04148\n'
s=clone(0,0).replace('struct G0 { u16','struct RO { void* operator new(unsigned int n) { RO* p = (RO*)fn_00c8f588(tls_00bdd1b0_0.f_0, n, 49); p->size = n; return p; } virtual ~RO(); u16').replace('s16 refs; int y[2]; CD c;','s16 refs; };\nstruct G0 : RO { int y[2]; CD c;').replace('virtual ~G0(); }','}')
C['00e04148']=[('a',s),('b',s.replace('char z[72]; Hk<E16> p; int z1;','int fz; char z[68]; Hk<E16> p; int z1;')),]
FR='extern "C" { void fn_00b2decc(void*); void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); }\n'
AR='template <class T> struct Ar { u32 cap; u32 n; T** d; void clr() { if (d) { for (u32 i = 0; i < n; i++) { T*& e = d[i]; if (e) { fn_00b2decc(e); e = 0; } } fn_00b2e380(d, cap * 4); d = 0; cap = 0; n = 0; } } ~Ar() { clr(); } };\n'
t=W+FR+AR+'''struct stub_C { virtual ~stub_C(); int z; };
struct Bf { u32 n; char* p; ~Bf() { if (p && n) fn_00b2e380(p, n); n = 0; p = 0; } };
struct P : stub_C { Bf b; virtual ~P() {} };
struct stub_Q { int z[3]; ~stub_Q(); };
struct T : P { stub_Q q; Ar<void> a, c; virtual ~T(); void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, 52); } };
T::~T() {}
// as ._ZN1TD0Ev 00c734b0
'''
C['00c734b0']=[('a',t)]
O3E|={'00c734b0','00c737c8'}
F('00b79ce4','''struct Ctx { u32* beg; u32* end; u32* cur; int (*cb)(Ctx*, u32); };
struct Rd { char z[20]; Ctx* c; char y[80]; char st[4]; };
struct T { char z[40]; int f; char y[9]; u8 on; char x[38]; Rd* r; void* p1; void* p2; int w; };
struct Dv; extern "C" { void fn_00bce100(int, int); void fn_00b82594(void*); void fn_00b83ecc(void*); void fn_00b83b18(void*); void fn_00b8313c(void*); void fn_00bce110(int, int, int); }
extern int dv;
static inline void cmd(Rd* r, u32 h, u32 v) { Ctx* c = r->c; if (c->cur + 2 > c->end) { if (c->cb(c, 2) != 0) return; } u32* p = c->cur; p[0] = h; p[1] = v; c->cur = p + 2; }
''','void @(T* t)','t->on = 1; fn_00bce100(dv, (t->f >> 31) & 2); fn_00b82594((char*)t->p2 + 24); fn_00b83ecc((char*)t->p1 + 24); fn_00b83b18((char*)t->r + 24); fn_00b8313c((char*)t->r + 104); cmd(t->r, 0x41db0, 0xffff); cmd(t->r, 0x41dac, 1); cmd(t->r, 0x41d7c, 0xffff0001); fn_00bce110(dv, 0, 1);')
if __name__=='__main__':
  for a,it in C.items():
    flags(['-O3'] if a<'00b8b000' or a in O3E else HK)
    if len(sys.argv)>1 and a not in sys.argv[1:]: continue
    try: go(a,it,3,70)
    except Exception as e: print(a,'EXC',str(e)[:200])
