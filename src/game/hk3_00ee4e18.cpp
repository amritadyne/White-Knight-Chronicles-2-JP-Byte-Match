#include "wkc2.h"
#include <ppu_intrinsics.h>
struct MSt { u32 z[4]; u32 m_16; u32 y[7]; u32 m_48; }; extern __thread MSt* tms __asm__("tls_00e36834_0"); static inline u32 tb() { u32 v; __asm__ volatile ("mftb %0" : "=r"(v)); return v; }
struct E3 { const char* n; u32 t; u32 w; }; static inline void tm(const char* n) { MSt* s = tms; if (s->m_48 > s->m_16) { E3* e = (E3*)s->m_16; e->n = n; e->t = tb(); s->m_16 = (u32)(e + 1); } }
typedef vector float V4;
struct hkBool { char v; hkBool(bool b) : v(b) {} operator bool() const { return v != 0; } };
struct Osb { virtual ~Osb() __asm__("fn_00ca29f0"); u32 a, b; };
struct Oss : Osb { Oss(char* p, int n) __asm__("fn_00c9ace8"); virtual ~Oss() {} Oss& operator<<(const char*) __asm__("fn_00ca2abc"); };
struct Er { virtual ~Er(); virtual void v2(); virtual void v3(); virtual int ms(int t, int id, const char* b, const char* f, int l); };
extern Er* g_01558b94;
struct Qu { u64 a, b; };
struct Rw { u32 z[4]; Qu q; u8 pr; u8 y[47]; };
struct Di { u8 z[6944]; Rw r[1]; const Rw* gp(int k) const { return &r[k]; } };
struct Pp { union { struct { int a, b; }; u64 d; }; u64 c; };
struct Cp { V4 a, b; Cp& operator=(const Cp& o) { a = o.a; b = o.b; return *this; } };
struct Pr { u32 x[2]; Pr& operator=(const Pr& o) { x[0] = o.x[0]; x[1] = o.x[1]; return *this; } };
static inline void cpw(u32* d, const u32* s, int n) { for (int k = 0; k < n; k++) *d++ = *s++; }
struct Bi { u32 x[7]; };
struct Ou { u8* c; u32 z[3]; void* mg; u32 z0[3]; u8 b[3072]; Cp cp; float t; u32 z1[3]; float sv; u32 z2[7]; Pp p; u32 p2; Bi x; int n; bool em() const { return c == b; } void rs() { c = b; t = 3.40282e+38f; n = 0; } };
struct Ib { Di* d; u32 z[19]; Qu q; u32 y[28]; void sq(const Rw& r) { q = r.q; } const Rw& gr(int t) const { return d->r[t]; } void sq2(int t) { q = d->r[t].q; } }; struct In : Ib { struct PV { const Rw* p; void operator=(const Rw* q) { p = q; } const Rw* operator->() const { return p; } } f; void s1(int t) { f = &d->r[t]; } };

struct Mg { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void pr(const void* a, const void* b, const In& i, Ou& o); };
struct Bo { u8 z[16]; s8 of; void* ow() const { return (char*)this + of; } };
struct En { u8 z0[3]; u8 sz; u32 z; Mg* m; s8 ty; const Bo* a; const Bo* b; };
struct Mm { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual void v11(); virtual void v12(); virtual void v13(); virtual void v14(); virtual void v15(); virtual void v16(); virtual void v17(); virtual void v18(); virtual void v19(); virtual void v20(); virtual void v21(); virtual void v22(); virtual void v23(); virtual void v24(); virtual void v25(); virtual hkBool ok(int n); int st; void ex() { *(volatile int*)&st = 1; } };
extern Mm* g_01557290;
extern "C" void fn_00e842a8(const En& e, In& i, Ou& o, Mg* m);
struct Ev { float t, sv; u8 pr; void* a; void* b; Mg* m; u32 z[2]; Cp cp; Pp p; u32 p2; Bi x; };
template<class T> struct Ar { T* d; int n; int c; int cp() const { return c & 0x3fffffff; } bool fu() const { return n == cp(); } int gs() const { return n; } T& operator[](int i) { return d[i]; } T& eo() { const int k = n; n = k + 1; return d[k]; } int gs9() const { return n; } };
struct Wd { u8 z[124]; const u8* d; };
struct O2 : Ou { O2(void* m) { t = 3.40282e+38f; p.a = 0; p.b = 0; mg = m; } };

struct E2 : En { };
struct Tk { u16 a, b, c; Ar<char*> s; };
struct Is { u8 z[84]; Tk tk; };
struct Si { u32 z[3]; const Wd* w; u32 z1[8]; Ar<Ev> q; void ad(const En& e, Ou& o); void go(Is* s, In& i) __asm__("xg"); };
inline void Si::ad(const En& e, Ou& o) { if (o.t == 3.40282e+38f) return; { Ar<Ev>& q2 = q; if (q2.n == q2.cp()) { char bf[512]; Oss os(bf, 512); os << "Toi event queue full, consider using HK_COLLIDABLE_QUALITY_DEBRIS for some objects or increase hkpWorldCinfo::m_sizeOfToiEventQueue"; g_01558b94->ms(1, 0xF0323454, bf, "Dynamics/World/Simulation/Continuous/hkpContinuousSimulation.cpp", 1043); return; }
 Ev* const vp = &q2.eo(); Ev& v = *vp; const float t9 = o.t; v.t = t9; v.pr = ((const Di*)w->d)->r[e.ty].pr; v.sv = o.sv; v.cp = o.cp; v.a = e.a->ow(); v.b = e.b->ow(); v.p = o.p; v.p2 = o.p2; v.m = e.m; { u32* d = v.x.x; const u32* s = o.x.x; for (int k = 0; k < 7; k++) *d++ = *s++; } } }
static inline int ags(const Ar<char*>& a) { return a.gs(); }
static inline char* agg(Ar<char*>& a, int k) { return a[k]; }
void Si::go(Is* s, In& i) { tm("TtNarrowPhase"); O2 o(s); Tk& tk = s->tk; for (int k = 0; k < ags(tk.s); ) { char* p = agg(tk.s, k); k++; char* q = k == tk.a ? p + tk.b : (k == ags(tk.s) ? p + tk.c : p + 512); while (q > p) { E2& e = *(E2*)p; __dcbt((char*)&e + 128); __dcbt(e.m); const Bo* a = e.a; const Bo* b = e.b; { i.f = &i.d->r[e.ty]; i.q = i.f->q; } o.rs(); fn_00e842a8(e, i, o, e.m); { Mm* m = g_01557290; if (!m->ok(0)) { *(u32*)&m->st = 1; tm("Et"); return; } if (m->st == 1) { *(u32*)&m->st = 1; tm("Et"); return; } } if (!o.em()) e.m->pr(a, b, i, o); ad(e, o);  p += e.sz; } } tm("Et"); }
// as .xg 00ee4e18
