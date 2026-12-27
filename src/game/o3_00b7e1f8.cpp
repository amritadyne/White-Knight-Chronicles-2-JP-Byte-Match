extern "C" void stub_any();
#include "wkc2.h"
extern "C" void stub_any();
struct Rs_00b7e1f8 { u32 z[3]; int rc; };
extern "C" { void fn_00b89af8(void*); void* fn_00c61740(void*, const char*); void* fn_00c6b7a8(void*); Rs_00b7e1f8* fn_00b7bf50(const char*, u32); Rs_00b7e1f8* fn_00b89d40(void*, u32, u32); }
void* operator new(__SIZE_TYPE__) __asm__("fn_00bc8b30"); void operator delete(void*) __asm__("fn_00bc8190");
extern char co[] __asm__("lbl_01552ac0"); struct Mg_00b7e1f8 { char z[80]; char m[4]; }; Mg_00b7e1f8 mg __asm__("lbl_01551208");
struct Hn_00b7e1f8 { Rs_00b7e1f8* p; inline Hn_00b7e1f8() : p(0) {} inline Hn_00b7e1f8(Rs_00b7e1f8* r) : p(r) { if (p) p->rc++; } inline Hn_00b7e1f8(const Hn_00b7e1f8& o) : p(o.p) { if (p) p->rc++; } inline ~Hn_00b7e1f8() { fn_00b89af8(this); } inline Hn_00b7e1f8& operator=(const Hn_00b7e1f8& o) { if (this != &o) { fn_00b89af8(this); p = o.p; if (p) p->rc++; } return *this; } };
#define LOG fn_00c6b7a8(fn_00c61740(co, "[mx] (error) host memory allocation failure"))
extern "C" { void fn_00b768c0(void*); void fn_00b84464(void*, void*); }
static inline Rs_00b7e1f8* al(u32 s) { Rs_00b7e1f8* r = fn_00b89d40(mg.m, s, 128); if (!r) LOG; return r; }
extern "C" { static __attribute__((noinline)) void stub_fn_00b7b244(void* a, void* b) { __asm__("" : : "r"(a), "r"(b)); stub_any(); } void fn_00bcdfb0(void*, u32, u32); }
struct Di_00b7e1f8 { u32 z0, z4, w8, w12, w16, z20; }; struct D_00b7e1f8 : Di_00b7e1f8 { u64 q24; };
struct Bo_00b7e1f8 { Hn_00b7e1f8 h; char b[16]; char* cur; inline Bo_00b7e1f8(Hn_00b7e1f8 o) : h(o), cur(b) { fn_00b768c0(this); } }; struct Ob_00b7e1f8 : Bo_00b7e1f8 { u64 q; inline Ob_00b7e1f8(const Hn_00b7e1f8& o) : Bo_00b7e1f8(o), q(0) {} };
int f_00b7e1f8(void* c, Ob_00b7e1f8** out, const D_00b7e1f8* d) { { Hn_00b7e1f8 h(al(d->w12 + 1024)); *out = new Ob_00b7e1f8(h); } const Di_00b7e1f8* e = d; (*out)->q = d->q24; fn_00bcdfb0((*out)->cur, e->w16, e->w8); stub_fn_00b7b244(c, *out); return 0; }
// as ._Z10f_00b7e1f8PvPP11Ob_00b7e1f8PK10D_00b7e1f8 00b7e1f8
