#include "wkc2.h"
typedef vector float V4;
struct hkBool { char v; hkBool(bool b) : v(b) {} operator bool() const { return v != 0; } };
struct Osb { virtual ~Osb() __asm__("fn_00ca29f0"); u32 a, b; };
struct Oss : Osb { Oss(char* p, int n) __asm__("fn_00c9ace8"); virtual ~Oss() {} Oss& operator<<(const char*) __asm__("fn_00ca2abc"); };
struct Er { virtual ~Er(); virtual void v2(); virtual void v3(); virtual int ms(int t, int id, const char* b, const char* f, int l); };
extern Er* g_01558b94;
struct Qu { u64 a, b; };
struct Rw { u32 z[4]; Qu q; u8 pr; u8 y[47]; };
struct Di { u8 z[6944]; Rw r[1]; const Rw* gp(int k) const { return &r[k]; } };
struct Cp { V4 a, b; Cp& operator=(const Cp& o) { a = o.a; b = o.b; return *this; } };
struct Pr { u32 x[2]; Pr& operator=(const Pr& o) { x[0] = o.x[0]; x[1] = o.x[1]; return *this; } };
static inline void cpw(u32* d, const u32* s, int n) { for (int k = 0; k < n; k++) *d++ = *s++; }
struct Bi { u32 x[7]; };
struct Ou { u8* c; u32 z[7]; u8 b[3072]; Cp cp; float t; u32 z1[3]; float sv; u32 z2[7]; Qu p; u32 p2; Bi x; int n; bool em() const { return c == b; } void rs() { c = b; n = 0; t = 3.40282e+38f; } };
struct Ib { Di* d; u32 z[19]; Qu q; u32 y[28]; void sq(const Rw& r) { q = r.q; } const Rw& gr(int t) const { return d->r[t]; } void sq2(int t) { q = d->r[t].q; } }; struct In : Ib { struct PV { const Rw* p; void operator=(const Rw* q) { p = q; } const Rw* operator->() const { return p; } } f; void s1(int t) { f = &d->r[t]; } };

struct Mg { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void pr(const void* a, const void* b, const In& i, Ou& o); };
struct Bo { u8 z[16]; s8 of; void* ow() const { return (char*)this + of; } };
struct En { u32 z[2]; Mg* m; s8 ty; const Bo* a; const Bo* b; };
struct Mm { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual void v11(); virtual void v12(); virtual void v13(); virtual void v14(); virtual void v15(); virtual void v16(); virtual void v17(); virtual void v18(); virtual void v19(); virtual void v20(); virtual void v21(); virtual void v22(); virtual void v23(); virtual void v24(); virtual void v25(); virtual hkBool ok(int n); int st; };
extern Mm* g_01557290;
extern "C" void fn_00e842a8(const En& e, In& i, Ou& o, Mg* m);
struct Ev { float t, sv; u8 pr; void* a; void* b; Mg* m; u32 z[2]; Cp cp; Qu p; u32 p2; Bi x; };
template<class T> struct Ar { T* d; int n; int c; int cp() const { return c & 0x3fffffff; } bool fu() const { return n == cp(); } T& eo() { const int k = n; n = k + 1; return d[k]; } int gs9() const { return n; } };
struct Wd { u8 z[124]; const u8* d; };
struct O2 : Ou { };

struct E2 : En { };
static inline void sg(Ib& i, const Rw& r) { i.q = r.q; }
struct I2 : In { };
static inline void sgx(In& i) { i.q = i.f->q; }
static inline void sfx(In& i, int t) { i.f = &i.d->r[t]; i.q = i.f->q; }
struct Si { u32 z[3]; const Wd* w; u32 z1[8]; Ar<Ev> q; void ad(const En& e, Ou& o); void go(En& e, In& i, O2& o) __asm__("xg"); };
inline void Si::ad(const En& e, Ou& o) { if (o.t == 3.40282e+38f) return; { Ar<Ev>& q2 = q; if (q2.n == q2.cp()) { char bf[512]; Oss os(bf, 512); os << "Toi event queue full, consider using HK_COLLIDABLE_QUALITY_DEBRIS for some objects or increase hkpWorldCinfo::m_sizeOfToiEventQueue"; g_01558b94->ms(1, 0xF0323454, bf, "Dynamics/World/Simulation/Continuous/hkpContinuousSimulation.cpp", 1043); return; }
 Ev* const vp = &q2.eo(); Ev& v = *vp; const float t9 = o.t; v.t = t9; v.pr = ((const Di*)w->d)->r[e.ty].pr; v.sv = o.sv; v.cp = o.cp; v.a = e.a->ow(); v.b = e.b->ow(); v.p = o.p; v.p2 = o.p2; v.m = e.m; { u32* d = v.x.x; const u32* s = o.x.x; for (int k = 0; k < 7; k++) *d++ = *s++; } } }
static inline bool pp(En& e, In& i, Ou& o) { fn_00e842a8(e, i, o, e.m); { Mm* m = g_01557290; if (!m->ok(0)) m->st = 1; if (m->st == 1) return false; } if (!o.em()) e.m->pr(e.a, e.b, i, o); return true; }
void Si::go(En& e, In& i, O2& o) { o.rs(); { i.f = &i.d->r[e.ty]; i.q = i.f->q; } if (pp(e, i, o)) ad(e, o); }
// as .xg 00ee5b08
