extern "C" void stub_any();
#include "wkc2.h"
extern "C" void stub_any();
struct Rs { u32 z[3]; int rc; };
extern "C" { void fn_00b89af8(void*); void* fn_00c61740(void*, const char*); void* fn_00c6b7a8(void*); Rs* fn_00b7bf50(const char*, u32); Rs* fn_00b89d40(void*, const char*, u32); }
void* operator new(__SIZE_TYPE__) __asm__("fn_00bc8b30"); void operator delete(void*) __asm__("fn_00bc8190");
extern char co[] __asm__("lbl_01552ac0"); struct Mg { char z[80]; char m[4]; }; Mg mg __asm__("lbl_01551208");
struct Hn { Rs* p; inline Hn() : p(0) {} inline Hn(Rs* r) : p(r) { if (p) p->rc++; } inline Hn(const Hn& o) : p(o.p) { if (p) p->rc++; } inline ~Hn() { fn_00b89af8(this); } inline Hn& operator=(const Hn& o) { if (this != &o) { fn_00b89af8(this); p = o.p; if (p) p->rc++; } return *this; } };
#define LOG fn_00c6b7a8(fn_00c61740(co, "[mx] (error) host memory allocation failure"))
extern "C" { void fn_00b768c0(void*); void fn_00b84464(void*, void*); }
static inline Rs* al(const char* s) { Rs* r = fn_00b89d40(mg.m, s, 128); if (!r) LOG; return r; }
struct Bo { Hn h; char b[16]; char* cur; inline Bo(Hn o) : h(o), cur(b) { fn_00b768c0(this); } };
struct Md { char z[1292]; inline Md(void* o) { fn_00b84464(this, o); } };
struct Ob : Bo { Md m; inline Ob(const Hn& o) : Bo(o), m(this) {} };
int f(void* c, Ob** out, const char* s) { Hn h(al(s)); *out = new Ob(h); return 0; }
// as ._Z1fPvPP2ObPKc 00b7e3bc
