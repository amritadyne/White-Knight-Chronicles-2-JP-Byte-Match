#include "wkc2.h"
enum Tq { U0, U1 = 40 };
struct SA { void* d; int n; }; struct HA { const struct Cl* c; void* d; int n; };
struct Mb { const char* n; const struct Cl* c; void* e; u8 ty; u8 sb; short k; u16 fl; const Cl& cl() const __asm__("fn_00c94ab0"); const Cl* cp() const __asm__("fn_00c94ab8"); Tq gq() const { return (Tq)ty; } Tq gs() const { return (Tq)sb; } int cs() const __asm__("fn_00c94ac8"); };
struct Cl { const char* nm() const __asm__("fn_00c92978"); const Cl* pa() const __asm__("fn_00c92980"); int nn() const __asm__("fn_00c92b90"); const Mb& mb(int i) const __asm__("fn_00c92b9c"); int nd() const __asm__("fn_00c92ae0"); const Mb& md(int i) const __asm__("fn_00c92b10"); int os() const __asm__("fn_00c92bb8"); };
struct Va { void* o; const Cl* c; };
struct Acc { u32 z[1]; Acc(const void* o, const Mb* m) __asm__("fn_00cd896c"); SA& sa(int i) __asm__("fn_00cd8868"); HA& ha(int i) __asm__("fn_00cd887c"); void* ad() __asm__("fn_00cd86d8"); };
struct Rg { virtual ~Rg(); virtual void a1(); virtual void a2(); virtual void a3(); virtual const Cl* lk(const char* n); };
static inline const Cl* lo(Rg* r, const Cl* c) { return r->lk(c->nm()); }
static inline const Cl* lr(Rg& r, const Cl* c) { return r.lk(c->nm()); }
static inline void one(Rg* r, const Cl*& f) { if (f) f = r->lk(f->nm()); }
static inline void on2(Rg* r, Va& f) { if (f.c) f.c = r->lk(f.c->nm()); }
static inline void vr(char* r, Va* v, int w) { for (int e = 0; e < w; e++) { on2(((Rg*)r), v[e]); } }
void wk(const void* p, const Cl* c, char* r, int n) __asm__("xg");
void wk(const void* p, const Cl* c, char* r, int n) { for (int i = 0; i < c->nd(); i++) { const Mb& m = c->md(i); if (m.fl & 0x400) continue; switch (m.gq()) {
 case 22: case 26: if (m.sb == 28) { const char* q = (const char*)p; for (int j = n - 1; j >= 0; j--) { Acc a(q, &m); SA& x = a.sa(0); vr(r, (Va*)x.d, x.n); q += c->os(); } } else if (m.sb == 25) { const char* q = (const char*)p; for (int j = n - 1; j >= 0; j--) { Acc a(q, &m); SA& x = a.sa(0); wk(x.d, &m.cl(), r, x.n); q += c->os(); } } break;
 case 28: { const int k = m.cs() ? m.cs() : 1; const char* q = (const char*)p; for (int j = n - 1; j >= 0; j--) { Acc a(q, &m); vr(r, (Va*)a.ad(), k); q += c->os(); } break; }
 case 25: { const int k = m.cs() ? m.cs() : 1; const char* q = (const char*)p; for (int j = n - 1; j >= 0; j--) { Acc a(q, &m); wk(a.ad(), &m.cl(), r, k); q += c->os(); } break; }
 } } }
// as .xg 00cf8c90
