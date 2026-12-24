extern "C" void stub_any();
#include "wkc2.h"
extern "C" void stub_any();
struct Rs { u32 z[3]; int rc; };
extern "C" { void fn_00b89af8(void*); void* fn_00c61740(void*, const char*); void* fn_00c6b7a8(void*); Rs* fn_00b7bf50(const char*, u32); Rs* fn_00b89d40(void*, u32, u32); }
void* operator new(__SIZE_TYPE__) __asm__("fn_00bc8b30"); void operator delete(void*) __asm__("fn_00bc8190");
extern char co[] __asm__("lbl_01552ac0"); struct Mg { char z[80]; char m[4]; }; Mg mg __asm__("lbl_01551208");
struct Hn { Rs* p; inline Hn() : p(0) {} inline Hn(Rs* r) : p(r) { if (p) p->rc++; } inline Hn(const Hn& o) : p(o.p) { if (p) p->rc++; } inline ~Hn() { fn_00b89af8(this); } inline Hn& operator=(const Hn& o) { if (this != &o) { fn_00b89af8(this); p = o.p; if (p) p->rc++; } return *this; } };
#define LOG fn_00c6b7a8(fn_00c61740(co, "[mx] (error) host memory allocation failure"))
extern "C" { void fn_00b768c0(void*); void fn_00b84464(void*, void*); }
static inline Rs* al(u32 s) { Rs* r = fn_00b89d40(mg.m, s, 128); if (!r) LOG; return r; }
extern "C" { static __attribute__((noinline)) void fn_00b7b244(void* a, void* b) { __asm__("" : : "r"(a), "r"(b)); stub_any(); } void fn_00bcdfb0(void*, u32, u32); }
struct Di { u32 z0, z4, w8, w12, w16, z20; }; struct D : Di { u64 q24; };
struct Bo { Hn h; char b[16]; char* cur; inline Bo(Hn o) : h(o), cur(b) { fn_00b768c0(this); } }; struct Ob : Bo { u64 q; inline Ob(const Hn& o) : Bo(o), q(0) {} };
int f(void* c, Ob** out, const D* d) { { Hn h(al(d->w12 + 1024)); *out = new Ob(h); } const Di* e = d; (*out)->q = d->q24; fn_00bcdfb0((*out)->cur, e->w16, e->w8); fn_00b7b244(c, *out); return 0; }
// as ._Z1fPvPP2ObPK1D 00b7e1f8
