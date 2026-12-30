#include "wkc2.h"
struct MSt { u32 z[4]; u32 m_16; u32 y[7]; u32 m_48; }; extern __thread MSt* tms __asm__("tls_00e36834_0"); static inline u32 tb() { u32 v; __asm__ volatile ("mftb %0" : "=r"(v)); return v; }
struct E3 { const char* n; u32 t; u32 w; }; static inline void tm(const char* n) { MSt* s = tms; if (s->m_48 > s->m_16) { E3* e = (E3*)s->m_16; e->n = n; e->t = tb(); s->m_16 = (u32)(e + 1); } }
struct Qu { u64 a, b; };
struct Rw { u32 z[4]; Qu q; u8 pr; u8 y[47]; };
struct Di { u8 z[6944]; Rw r[8]; };
struct Dh { Di* p; Di* operator->() const { return p; } operator Di*() const { return p; } };
struct B0 { u32 q; }; struct B1 : B0 { };
struct Ou { u8* c; u32 z[3]; void* mg; u32 z0[3]; u8 b[3104]; float t; u32 z1[11]; struct Cs { float a, b; Cs() : a(0), b(0) {} } cs; u32 z2[10]; int n; bool em() const { return c == b; } void rs() { c = b; t = 3.40282e+38f; n = 0; } Ou(void* m) { mg = m; } };
struct In { Dh d; u32 z[19]; Qu q; u32 y[28]; const void* f; };
struct Mg { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void pr(const void* a, const void* b, const In& i, Ou& o); };
struct En { u32 z[2]; Mg* m; s8 ty; const void* a; const void* b; };
struct O2 : Ou { O2(B0* m) : Ou(m) {} }; struct I2 : In { }; struct E2 : En { };
extern "C" void fn_00e842a8(const En& e, In& i, Ou& o, Mg* m);
extern "C" void xg(void* me, En** es, int n, In& i, B1* mg);
static inline void pp(En& e, In& i, Ou& o) { fn_00e842a8(e, i, o, e.m); if (!o.em()) e.m->pr(e.a, e.b, i, o); }
void xg(void* me, En** es, int n, In& i, B1* mg) { tm("TtNarrowPhaseTOI"); for (int k = 0; k < n; k++) { En& e = *es[k]; O2 o(mg); o.rs(); i.f = &i.d->r[7]; i.q = i.d->r[e.ty].q; pp(e, i, o); } tm("Et"); }
// as .xg 00edf3e0
