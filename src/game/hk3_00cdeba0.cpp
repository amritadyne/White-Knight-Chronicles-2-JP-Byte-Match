#include "wkc2.h"
enum Tp { T0 = -1, T1 = 1, TM_ = 40 };
enum Tq { U0, U1 = 40 };
struct SA { void* d; int n; }; struct HA { const struct Cl* c; void* d; int n; };
struct Mb { const char* n; const struct Cl* c; void* e; u8 ty; u8 sb; short k; u16 fl; const Cl& cl() const __asm__("fn_00c94ab0"); const Cl* cp() const __asm__("fn_00c94ab8"); Tp gt() const { return (Tp)ty; } Tq gq() const { return (Tq)ty; } int gi() const { return ty; } int cs() const __asm__("fn_00c94ac8"); };
struct Cl { const char* nm() const __asm__("fn_00c92978"); const Cl* pa() const __asm__("fn_00c92980"); int nn() const __asm__("fn_00c92b90"); const Mb& mb(int i) const __asm__("fn_00c92b9c"); int nd() const __asm__("fn_00c92ae0"); const Mb& md(int i) const __asm__("fn_00c92b10"); int os() const __asm__("fn_00c92bb8"); };
struct Acc { u32 z[4]; Acc(const void* o, const Mb* m) __asm__("fn_00cd896c"); SA& sa(int i) __asm__("fn_00cd8868"); HA& ha(int i) __asm__("fn_00cd887c"); void* ad() __asm__("fn_00cd86d8"); };
struct Nd { virtual ~Nd(); virtual void a1(); virtual void a2(); virtual void a3(); virtual const Cl* lk(const char* n); virtual void a5(); virtual void a6(); virtual void ad(const Cl* c, int k); };
static void wt(Nd* n, const Cl* c) __asm__("xh");
static inline __attribute__((used)) void wt(Nd* n, const Cl* c) { if (c == 0 || n->lk(c->nm())) return; n->ad(c, 0); wt(n, c->pa()); for (int i = 0; i < c->nn(); i++) wt(n, c->mb(i).cp()); }
void wk(Nd* s, const void* p, const Cl* c, int n) __asm__("xg");
void wk(Nd* s, const void* p, const Cl* c, int n) { for (int i = 0; i < c->nn(); i++) { const Mb& m = c->mb(i); if ((m.fl & 0x400) == 0) switch (m.gq()) {
 case 25: { int k = 1; if (m.cs()) k = m.cs(); const char* q = (const char*)p; int j = n; while (--j >= 0) { Acc a(q, &m); wk(s, a.ad(), &m.cl(), k); q += c->os(); } break; }
 case 22: case 26: if (m.sb == 25) { const char* q = (const char*)p; int j = n; while (--j >= 0) { Acc a(q, &m); SA& x = a.sa(0); if (x.d && x.n) wk(s, x.d, &m.cl(), x.n); q += c->os(); } } break;
 case 27: const char* q = (const char*)p; int j = n; while (--j >= 0) { Acc a(q, &m); const HA& x = a.ha(0); wt(s, x.c); if (x.c && x.d && x.n) wk(s, x.d, x.c, x.n); q += c->os(); } break;
 } } }
// as .xg 00cdeba0
// as .xh 00cde9a0
