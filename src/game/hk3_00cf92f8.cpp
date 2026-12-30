#include "wkc2.h"
enum Tq { U0, U1 = 40 };
struct SA { void* d; int n; }; struct HA { const struct Cl* c; void* d; int n; };
struct Mb { const char* n; const struct Cl* c; void* e; u8 ty; u8 sb; short k; u16 fl; const Cl& cl() const __asm__("fn_00c94ab0"); const Cl* cp() const __asm__("fn_00c94ab8"); Tq gq() const { return (Tq)ty; } Tq gs() const { return (Tq)sb; } int cs() const __asm__("fn_00c94ac8"); };
struct Cl { const char* nm() const __asm__("fn_00c92978"); const Cl* pa() const __asm__("fn_00c92980"); int nn() const __asm__("fn_00c92b90"); const Mb& mb(int i) const __asm__("fn_00c92b9c"); int nd() const __asm__("fn_00c92ae0"); const Mb& md(int i) const __asm__("fn_00c92b10"); int os() const __asm__("fn_00c92bb8"); };
struct Va { void* o; const Cl* c; };
struct Acc { u32 z[1]; Acc(const void* o, const Mb* m) __asm__("fn_00cd896c"); SA& sa(int i) __asm__("fn_00cd8868"); HA& ha(int i) __asm__("fn_00cd887c"); void* ad() __asm__("fn_00cd86d8"); };
struct Rg { virtual ~Rg(); virtual void a1(); virtual void a2(); virtual void a3(); virtual const Cl* lk(const char* n); };
struct hkBool { char v; hkBool(bool b) : v(b) {} operator bool() const { return v != 0; } };
struct Mp { hkBool has(const void* k) const { return (int)fk(k) <= hm; }  void* d; int n; int hm; u32 fk(const void* k) const __asm__("fn_00cb8954"); void in(const void* k, const void* v) __asm__("fn_00cb92e4"); };
struct Nd { virtual ~Nd(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void a4(); virtual void a5(); virtual void ad(const Cl* c, const Cl* d, const char* z); virtual void a7(); virtual void a8(const Cl* c); };
extern const char lbl_01557468[];
static inline void vr(Nd* s, void* r, Mp& h, Va* v, int w) { for (int e = 0; e < w; e++) { if (v[e].c && !h.has(v[e].c)) { const Cl* const d = ((Rg*)r)->lk(v[e].c->nm()); if (d == 0) { s->ad(v[e].c, 0, 0); } else { h.in(d, v[e].c); s->ad(v[e].c, d, lbl_01557468); s->a8(d); } } } }
void wk(Nd* s, const void* p, const Cl* c, void* r, int n, Mp& h) __asm__("xg");
void wk(Nd* s, const void* p, const Cl* c, void* r, int n, Mp& h) { for (int i = 0; i < c->nd(); i++) { const Mb& m = c->md(i); if ((m.fl & 0x400) == 0) switch (m.gq()) {
 case 28: { int k = 1; if (m.cs()) k = m.cs(); const char* q = (const char*)p; for (int j = n - 1; j >= 0; j--) { Acc a(q, &m); vr(s, r, h, (Va*)a.ad(), k); q += c->os(); } break; }
 case 22: case 26: if (m.sb == 28) { const char* q = (const char*)p; for (int j = n - 1; j >= 0; j--) { Acc a(q, &m); SA& x = a.sa(0); vr(s, r, h, (Va*)x.d, x.n); q += c->os(); } } else if (m.sb == 25) { const char* q = (const char*)p; for (int j = n - 1; j >= 0; j--) { Acc a(q, &m); SA& x = a.sa(0); wk(s, x.d, &m.cl(), r, x.n, h); q += c->os(); } } break;
 case 25: { int k = 1; if (m.cs()) k = m.cs(); const char* q = (const char*)p; for (int j = n - 1; j >= 0; j--) { Acc a(q, &m); wk(s, a.ad(), &m.cl(), r, k, h); q += c->os(); } break; }
 } } }
// as .xg 00cf92f8
