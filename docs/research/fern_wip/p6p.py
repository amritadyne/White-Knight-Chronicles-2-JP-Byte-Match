import p6o; from p6o import *
PO=dict(C); C.clear()
s=PO['00c734b0'][0][1].replace('~Bf() { if (p && n) fn_00b2e380(p, n); n = 0; p = 0; }','~Bf() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); n = 0; p = 0; }').replace('struct P : stub_C { Bf b; virtual ~P() {} };','struct X : stub_C { Bf b; virtual ~X() {} };\nstruct P : X { virtual ~P() {} };')
C['00c734b0']=[('a',s)]; C['00c737c8']=[('a',s.replace('00c734b0','00c737c8').replace('p, 52)','p, 52)'))]
s=PO['00e04148'][0][1]
i=s.index('template <class T> struct Hk'); j=s.index('\n',i)
h=s[i:j]
s=s[:j]+'\n'+h.replace('struct Hk','struct Ha').replace('Hk()','Ha()',1).replace('Ha() : d(0), n(0), cap(0x80000000) {} ','').replace('const Hk&','const Ha&')+s[j:]
s=s.replace('Hk<E16> p;','Ha<E16> p;').replace('Hk<void*> a, b;','Ha<void*> a, b;')
C['00e04148']=[('a',s),('b',s.replace('G* n = new G(c.s, mo); n->c.f = c.f;','void* f = c.f; G* n = new G(c.s, mo); n->c.f = f;')),('c',s.replace('G* n = new G(c.s, mo); n->c.f = c.f;','CD& q = c; Sh* sh = q.s; void* f = q.f; G* n = new G(sh, mo); n->c.f = f;'))]
s=PO['00b79ce4'][0][1].replace('(t->f >> 31) & 2','(t->f & 1) << 1').replace('int w; };','volatile int w; };').replace('00bce100(int, int)','00bce100(u32, u32)').replace('00bce110(int,','00bce110(u32,').replace('extern int dv','extern u32 dv')
C['00b79ce4']=[('a',s.replace('cmd(t->r, 0x41db0','t->w; cmd(t->r, 0x41db0')),('b',s.replace('cmd(t->r, 0x41db0','t->w; cmd(t->r, 0x41db0').replace('if (c->cb(c, 2) != 0) return; } u32* p = c->cur; p[0] = h; p[1] = v; c->cur = p + 2;','if (c->cb(c, 2) != 0) return; } u32* p = c->cur; c->cur = p + 2; p[0] = h; p[1] = v;'))]
# fc8ce0
FA='''struct Mm { u32 f_0; };
extern __thread Mm tls_00bdd1b0_0;
extern "C" { void fn_01057194(u32, void*, int, int); void* fn_01057264(u32, int, int); void fn_01057274(void*); void fn_010571c4(void*, int, int); }
template <class T> struct Hk { T* d; int n; int cap; Hk() : d(0), n(0), cap(0x80000000) {} T& operator[](int i) { return d[i]; } void ss(int m) { int c = cap & 0x3fffffff; if (c < m) { int c2 = c * 2; fn_010571c4(this, m < c2 ? c2 : m, sizeof(T)); } n = m; } Hk& operator=(const Hk& o) { if ((cap & 0x3fffffff) < o.n) { if (cap >= 0) fn_01057194(tls_00bdd1b0_0.f_0, d, (cap & 0x3fffffff) * sizeof(T), 24); d = (T*)fn_01057264(tls_00bdd1b0_0.f_0, o.n * sizeof(T), 24); cap = o.n | (cap & 0x40000000); } n = o.n; cp(d, o.d, n); return *this; } static void cp(T* a, const T* b, int n) { for (int i = 0; i < n; i++) a[i] = b[i]; } };
struct Sk { int z[4]; int n; };
struct RO { u16 size; s16 refs; RO() : refs(1) {} virtual ~RO(); };
struct T : RO { Hk<void*> a, b; Hk<int> c; Sk* s; T(const Hk<void*>& x, const Hk<void*>& y, Sk* k); virtual ~T(); };
'''
bd='{ a = x; b = y; for (int i = 0; i < a.n; i++) if (a[i]) fn_01057274(a[i]); for (int i = 0; i < b.n; i++) if (b[i]) fn_01057274(b[i]); c.ss(s->n); for (int i = 0; i < s->n; i++) c[i] = i; }'
s=W+FA+'T::T(const Hk<void*>& x, const Hk<void*>& y, Sk* k) : s(k) '+bd+'\n// as ._ZN1TC1ERK2HkIPvES4_P2Sk 00fc8ce0\n'
C['00fc8ce0']=[('a',s),('b',s.replace('s->n','k->n')),('c',s.replace('for (int i = 0; i < a.n; i++) if (a[i]) fn_01057274(a[i]); for (int i = 0; i < b.n; i++) if (b[i]) fn_01057274(b[i]);','for (int i = 0; i < a.n; i++) { void* p = a[i]; if (p) fn_01057274(p); } for (int i = 0; i < b.n; i++) { void* p = b[i]; if (p) fn_01057274(p); }').replace('s->n','k->n'))]
if __name__=='__main__':
  for a,it in C.items():
    flags(['-O3'] if a<'00b8b000' or a in O3E else HK)
    if len(sys.argv)>1 and a not in sys.argv[1:]: continue
    try: go(a,it,3,45)
    except Exception as e: print(a,'EXC',str(e)[:200])
