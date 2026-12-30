#include "wkc2.h"
#include <altivec.h>
typedef vector float V4; typedef vector unsigned char B4; typedef vector unsigned int U4;
struct TM_ { void* ac(int n, int cls) __asm__("fn_00c8f588"); void de(void* p, int n, int cls) __asm__("fn_00c8f930"); };
extern __thread TM_* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct Osb { virtual ~Osb() __asm__("fn_00ca29f0"); u32 a, b; };
struct Oss : Osb { Oss(char* p, int n) __asm__("fn_00c9ace8"); virtual ~Oss() {} Oss& operator<<(const char*) __asm__("fn_00ca2abc"); };
struct Er { virtual ~Er(); virtual void v2(); virtual void v3(); virtual int ms(int t, int id, const char* b, const char* f, int l); };
extern Er* g_01558b94;
struct hkBool { char v; hkBool(bool b) : v(b) {} operator bool() const { return v != 0; } hkBool() {} };
struct RO { virtual ~RO(); u16 ms, rc; void* operator new(__SIZE_TYPE__ n) { RO* c = (RO*)TM->ac(n, 44); c->ms = n; return c; } void rm() __asm__("fn_00c922e8"); };
template<class T> struct Ar { T* d; int n; int c; T& operator[](int i) { return d[i]; } const T& operator[](int i) const { return d[i]; } int gs() const { return n; } T& bk() { return d[n - 1]; } };
static inline V4 ZERO() { const V4 z = {0,0,0,0}; return z; }
static inline B4 PA() { const B4 z = {4,5,6,7,8,9,10,11,0,1,2,3,12,13,14,15}; return z; } static inline B4 PB() { const B4 z = {8,9,10,11,0,1,2,3,4,5,6,7,12,13,14,15}; return z; } static inline U4 MW() { const U4 z = {0,0,0,0xffffffff}; return z; }
static inline V4 hs(V4 d) { V4 e = vec_add(d, vec_sld(d, d, 8)); return vec_add(e, vec_sld(e, e, 4)); }
struct Vv { V4 q; Vv() {} };
struct Qt { V4 q; Qt() {} void mi(const Qt& a, const Qt& b) { V4 r = vec_madd(vec_perm(b.q, b.q, PA()), vec_perm(a.q, a.q, PB()), ZERO()); r = vec_nmsub(vec_perm(b.q, b.q, PB()), vec_perm(a.q, a.q, PA()), r); r = vec_madd(b.q, vec_splat(a.q, 3), r); r = vec_nmsub(a.q, vec_splat(b.q, 3), r); const V4 d = vec_splat(hs(vec_madd(a.q, b.q, ZERO())), 0); q = vec_sel(r, d, MW()); } };
struct Rb { u8 z[352]; Qt r; const Qt& gr() const { return r; } };
struct Da; struct Mo : RO { virtual void s2(); virtual void s3(); virtual Mo* cl() const; };
struct Co : RO { u32 u; Da* d; u32 y; Rb* a; Rb* b; };
struct If { u8 z[76]; hkBool f; u8 y[3]; };
struct PD : RO { u32 z[4]; Ar<If> l; u32 y[7]; PD() __asm__("fn_00e5f4a0"); void ad(const Vv& a, const Vv& b, const Qt& q, Mo* x, Mo* y, Mo* z) __asm__("fn_00e5f2ec"); };
struct Ch : RO { u32 z[12]; Ar<Rb*> e; u32 y; Ch(PD* d) __asm__("fn_00e5db54"); void ae(Rb* e) __asm__("fn_00e5d8c8"); };
int gp(Co* c, Vv& a, Vv& b) __asm__("fn_00f035e0"); void gm(Da* d, Mo*& a, Mo*& b, Mo*& c) __asm__("fn_00f03408");
template<class T> static inline void sw(T& a, T& b) { T t = a; a = b; b = t; }
#define ER(L, I, M) { char bf[512]; Oss os(bf, 512); os << M; g_01558b94->ms(1, I, bf, "Constraint/Chain/hkpConstraintChainUtil.cpp", L); }
Ch* xg(const Ar<Co*>& a, hkBool cp) __asm__("xg");
Ch* xg(const Ar<Co*>& a, hkBool cp) {
 PD* d = new PD; Ch* c = new Ch(d);
 Rb* e = a[0]->a; if (a.gs() > 1) { if (a[1]->a == e || a[1]->b == e) e = a[0]->b; }
 c->ae(e);
 for (int i = 0; i < a.gs(); i++) {
  Vv p, q; int ok = gp(a[i], p, q); if (ok == 1) { ER(183, 0xabbad88d, "Not supported types of constraints used to build a chain!"); d->rm(); c->rm(); return 0; } if (a[i]->a != c->e.bk()) { sw(p, q); if (a[i]->b != c->e.bk()) { ER(194, 0xabbad88d, "Constraints are not ordered properly ! Two consecutive constraint share no common hkpEntity."); d->rm(); c->rm(); return 0; } } { Qt r; r.mi(a[i]->a->gr(), a[i]->b->gr()); { Mo* m[3]; Mo*& x = m[0]; Mo*& y = m[1]; Mo*& z = m[2]; gm(a[i]->d, x, y, z); if (!x) { ER(207, 0xabba88d3, "No motors extracted from the original constraint."); d->rm(); c->rm(); return 0; } if (!y) y = x; if (!z) z = x; if (cp) { x = x->cl(); y = y->cl(); z = z->cl(); } d->ad(p, q, r, x, y, z); } } if (a[i]->a == c->e.bk()) { d->l.bk().f = true; c->ae(a[i]->b); } else { c->ae(a[i]->a); }
 }
 d->rm(); return c; }
int z1[sizeof(PD) == 64 ? 1 : -1], z2[sizeof(Ch) == 72 ? 1 : -1], z3[__builtin_offsetof(Ch, e) == 56 ? 1 : -1];
// as .xg 00f42038
