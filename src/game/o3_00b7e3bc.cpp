extern "C" void stub_any();
#include "wkc2.h"
extern "C" void stub_any();
struct Rs_00b7e3bc { u32 z[3]; int rc; };
extern "C" { void fn_00b89af8(void*); void* fn_00c61740(void*, const char*); void* fn_00c6b7a8(void*); Rs_00b7e3bc* fn_00b7bf50(const char*, u32); Rs_00b7e3bc* fn_00b89d40(void*, const char*, u32); }
void* operator new(__SIZE_TYPE__) __asm__("fn_00bc8b30"); void operator delete(void*) __asm__("fn_00bc8190");
extern char co[] __asm__("lbl_01552ac0"); struct Mg_00b7e3bc { char z[80]; char m[4]; }; Mg_00b7e3bc mg __asm__("lbl_01551208");
struct Hn_00b7e3bc { Rs_00b7e3bc* p; inline Hn_00b7e3bc() : p(0) {} inline Hn_00b7e3bc(Rs_00b7e3bc* r) : p(r) { if (p) p->rc++; } inline Hn_00b7e3bc(const Hn_00b7e3bc& o) : p(o.p) { if (p) p->rc++; } inline ~Hn_00b7e3bc() { fn_00b89af8(this); } inline Hn_00b7e3bc& operator=(const Hn_00b7e3bc& o) { if (this != &o) { fn_00b89af8(this); p = o.p; if (p) p->rc++; } return *this; } };
#define LOG fn_00c6b7a8(fn_00c61740(co, "[mx] (error) host memory allocation failure"))
extern "C" { void fn_00b768c0(void*); void fn_00b84464(void*, void*); }
static inline Rs_00b7e3bc* al(const char* s) { Rs_00b7e3bc* r = fn_00b89d40(mg.m, s, 128); if (!r) LOG; return r; }
struct Bo_00b7e3bc { Hn_00b7e3bc h; char b[16]; char* cur; inline Bo_00b7e3bc(Hn_00b7e3bc o) : h(o), cur(b) { fn_00b768c0(this); } };
struct Md_00b7e3bc { char z[1292]; inline Md_00b7e3bc(void* o) { fn_00b84464(this, o); } };
struct Ob_00b7e3bc : Bo_00b7e3bc { Md_00b7e3bc m; inline Ob_00b7e3bc(const Hn_00b7e3bc& o) : Bo_00b7e3bc(o), m(this) {} };
int f_00b7e3bc(void* c, Ob_00b7e3bc** out, const char* s) { Hn_00b7e3bc h(al(s)); *out = new Ob_00b7e3bc(h); return 0; }
// as ._Z10f_00b7e3bcPvPP11Ob_00b7e3bcPKc 00b7e3bc
