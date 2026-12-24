extern "C" void stub_any();
#include "wkc2.h"
extern "C" void stub_any();
struct Rs_00b7e554 { u32 z[3]; int rc; };
extern "C" { void fn_00b89af8(void*); void* fn_00c61740(void*, const char*); void* fn_00c6b7a8(void*); static __attribute__((noinline)) Rs_00b7e554* stub_fn_00b7bf50(const char* s, u32 n) { __asm__("" : : "r"(s), "r"(n)); stub_any(); Rs_00b7e554* r; __asm__("" : "=r"(r)); return r; } Rs_00b7e554* fn_00b89d40(void*, const char*, u32); }
void* operator new(__SIZE_TYPE__) __asm__("fn_00bc8b30"); void operator delete(void*) __asm__("fn_00bc8190");
extern char co[] __asm__("lbl_01552ac0"); struct Mg_00b7e554 { char z[80]; char m[4]; }; Mg_00b7e554 mg __asm__("lbl_01551208");
struct Hn_00b7e554 { Rs_00b7e554* p; inline Hn_00b7e554() : p(0) {} inline Hn_00b7e554(Rs_00b7e554* r) : p(r) { if (p) p->rc++; } inline Hn_00b7e554(const Hn_00b7e554& o) : p(o.p) { if (p) p->rc++; } inline ~Hn_00b7e554() { fn_00b89af8(this); } inline Hn_00b7e554& operator=(const Hn_00b7e554& o) { if (this != &o) { fn_00b89af8(this); p = o.p; if (p) p->rc++; } return *this; } };
#define LOG fn_00c6b7a8(fn_00c61740(co, "[mx] (error) host memory allocation failure"))
static inline Rs_00b7e554* al(const char* s);
struct Bo_00b7e554 { Hn_00b7e554 h; inline Bo_00b7e554() {} virtual void v0(); }; struct Ob_00b7e554 : Bo_00b7e554 {  inline Ob_00b7e554() {} virtual void v0(); };
static inline Rs_00b7e554* al(const char* s) { Rs_00b7e554* r = fn_00b89d40(mg.m, s, 128); if (!r) LOG; return r; }
int f_00b7e554(void* c, Ob_00b7e554** out, const char* s, int m) { Ob_00b7e554* o = new Ob_00b7e554; Rs_00b7e554* r; if (m == 1) { r = fn_00b89d40(mg.m, s, 128); if (!r) LOG; } else r = stub_fn_00b7bf50(s, 128); { Hn_00b7e554 h(r); o->h = h; } *out = o; return 0; }
// as ._Z10f_00b7e554PvPP11Ob_00b7e554PKci 00b7e554
