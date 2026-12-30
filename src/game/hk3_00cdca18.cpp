#include "wkc2.h"
enum Tq { U0, U1 = 40 };
struct SA { void* d; int n; }; struct HA { const struct Cl* c; void* d; int n; };
struct Mb { const char* n; const struct Cl* c; void* e; u8 ty; u8 sb; short k; u16 fl; const Cl& cl() const __asm__("fn_00c94ab0"); const Cl* cp() const __asm__("fn_00c94ab8"); Tq gq() const { return (Tq)ty; } Tq gs() const { return (Tq)sb; } int cs() const __asm__("fn_00c94ac8"); };
struct Cl { const char* nm() const __asm__("fn_00c92978"); const Cl* pa() const __asm__("fn_00c92980"); int nn() const __asm__("fn_00c92b90"); const Mb& mb(int i) const __asm__("fn_00c92b9c"); int nd() const __asm__("fn_00c92ae0"); const Mb& md(int i) const __asm__("fn_00c92b10"); int os() const __asm__("fn_00c92bb8"); };
struct Va { void* o; const Cl* c; };
struct Acc { u32 z[1]; Acc(const void* o, const Mb* m) __asm__("fn_00cd896c"); SA& sa(int i) __asm__("fn_00cd8868"); HA& ha(int i) __asm__("fn_00cd887c"); void* ad() __asm__("fn_00cd86d8"); };
extern "C" const char* fn_00c87a30(const char* s);
struct Tk { virtual ~Tk(); virtual void a1(); virtual void a2(); virtual void ad(const void* p); };
struct Nd { u32 m_0; Tk* m_4; void st(const char*& p) { if ((u32)p & 1) { p = fn_00c87a30((const char*)(u32)p); m_4->ad(p); } } };
void wk(Nd* s, const void* p, const Cl* c, int n) __asm__("xg");
void wk(Nd* s, const void* p, const Cl* c, int n) { for (int i = 0; i < c->nd(); i++) { const Mb& m = c->md(i); if (m.fl & 0x400) continue; switch (m.gq()) {
 case 22: case 26: if (m.sb == 25) { const char* q = (const char*)p; for (int j = n - 1; j >= 0; j--) { Acc a(q, &m); SA& x = a.sa(0); wk(s, x.d, &m.cl(), x.n); q += c->os(); } } else if (m.sb == 29) { const char* q = (const char*)p; for (int j = n - 1; j >= 0; j--) { Acc a(q, &m); SA& x = a.sa(0); const char** v = (const char**)x.d; const int w = x.n; for (int e = 0; e < w; e++) s->st(v[e]); q += c->os(); } } break;
 case 25: { int k = 1; if (m.cs()) k = m.cs(); const char* q = (const char*)p; for (int j = n - 1; j >= 0; j--) { Acc a(q, &m); wk(s, a.ad(), &m.cl(), k); q += c->os(); } break; }
 case 27: { const char* q = (const char*)p; int j = n - 1; lx: if (j >= 0) { Acc a(q, &m); HA& x = a.ha(0); if (x.d && x.c) wk(s, x.d, x.c, x.n); q += c->os(); j--; goto lx; } break; }
 case 29: { int k = 1; if (m.cs()) k = m.cs(); const char* q = (const char*)p; for (int j = n - 1; j >= 0; j--) { Acc a(q, &m); const char** v = (const char**)a.ad(); const int w = k; for (int e = 0; e < w; e++) s->st(v[e]); q += c->os(); } break; }
 } } }
// as .xg 00cdca18
