extern "C" void stub_any();
#include "wkc2.h"
extern "C" void stub_any();
struct Rs_00b7e84c { u32 z[3]; int rc; };
extern "C" { void fn_00b89af8(void*); void* fn_00c61740(void*, const char*); void* fn_00c6b7a8(void*); static __attribute__((noinline)) Rs_00b7e84c* stub_fn_00b7bf50(const char* s, u32 n) { __asm__("" : : "r"(s), "r"(n)); stub_any(); Rs_00b7e84c* r; __asm__("" : "=r"(r)); return r; } Rs_00b7e84c* fn_00b89d40(void*, const char*, u32); }
void* operator new(__SIZE_TYPE__) __asm__("fn_00bc8b30"); void operator delete(void*) __asm__("fn_00bc8190");
extern char co[] __asm__("lbl_01552ac0"); struct Mg_00b7e84c { char z[80]; char m[4]; }; Mg_00b7e84c mg __asm__("lbl_01551208");
struct Hn_00b7e84c { Rs_00b7e84c* p; inline Hn_00b7e84c() : p(0) {} inline Hn_00b7e84c(Rs_00b7e84c* r) : p(r) { if (p) p->rc++; } inline Hn_00b7e84c(const Hn_00b7e84c& o) : p(o.p) { if (p) p->rc++; } inline ~Hn_00b7e84c() { fn_00b89af8(this); } inline Hn_00b7e84c& operator=(const Hn_00b7e84c& o) { if (this != &o) { fn_00b89af8(this); p = o.p; if (p) p->rc++; } return *this; } };
#define LOG fn_00c6b7a8(fn_00c61740(co, "[mx] (error) host memory allocation failure"))
static inline Rs_00b7e84c* al(const char* s);
struct Bo_00b7e84c { Hn_00b7e84c h; inline Bo_00b7e84c() {} virtual void v0(); }; struct Ob_00b7e84c : Bo_00b7e84c { u8 b; inline Ob_00b7e84c() {} virtual void v0(); };
static inline Rs_00b7e84c* al(const char* s) { Rs_00b7e84c* r = fn_00b89d40(mg.m, s, 128); if (!r) LOG; return r; }
int f_00b7e84c(void* c, Ob_00b7e84c** out, const char* s, bool b, int m) { Ob_00b7e84c* o = new Ob_00b7e84c; Rs_00b7e84c* r; if (m == 1) { r = fn_00b89d40(mg.m, s, 128); if (!r) LOG; } else r = stub_fn_00b7bf50(s, 128); { Hn_00b7e84c h(r); o->h = h; } o->b = b; *out = o; return 0; }
// as ._Z10f_00b7e84cPvPP11Ob_00b7e84cPKcbi 00b7e84c
