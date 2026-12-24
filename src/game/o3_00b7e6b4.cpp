extern "C" void stub_any();
#include "wkc2.h"
extern "C" void stub_any();
struct Rs_00b7e6b4 { u32 z[3]; int rc; };
extern "C" { void fn_00b89af8(void*); void* fn_00c61740(void*, const char*); void* fn_00c6b7a8(void*); Rs_00b7e6b4* fn_00b7bf50(const char*, u32); Rs_00b7e6b4* fn_00b89d40(void*, const char*, u32); }
void* operator new(__SIZE_TYPE__) __asm__("fn_00bc8b30"); void operator delete(void*) __asm__("fn_00bc8190");
extern char co[] __asm__("lbl_01552ac0"); struct Mg_00b7e6b4 { char z[80]; char m[4]; }; Mg_00b7e6b4 mg __asm__("lbl_01551208");
struct Hn_00b7e6b4 { Rs_00b7e6b4* p; inline Hn_00b7e6b4() : p(0) {} inline Hn_00b7e6b4(Rs_00b7e6b4* r) : p(r) { if (p) p->rc++; } inline Hn_00b7e6b4(const Hn_00b7e6b4& o) : p(o.p) { if (p) p->rc++; } inline ~Hn_00b7e6b4() { fn_00b89af8(this); } inline Hn_00b7e6b4& operator=(const Hn_00b7e6b4& o) { if (this != &o) { fn_00b89af8(this); p = o.p; if (p) p->rc++; } return *this; } };
#define LOG fn_00c6b7a8(fn_00c61740(co, "[mx] (error) host memory allocation failure"))
extern "C" { void fn_00b768c0(void*); void fn_00b84374(void*, void*); }
static inline Rs_00b7e6b4* al(const char* s) { Rs_00b7e6b4* r = fn_00b89d40(mg.m, s, 128); if (!r) LOG; return r; }
struct Bo_00b7e6b4 { Hn_00b7e6b4 h; char b[16]; char* cur; inline Bo_00b7e6b4(Hn_00b7e6b4 o) : h(o), cur(b) { fn_00b768c0(this); } };
struct Md_00b7e6b4 { char z[376]; inline Md_00b7e6b4(void* o) { fn_00b84374(this, o); } };
struct Ob_00b7e6b4 : Bo_00b7e6b4 { Md_00b7e6b4 m; inline Ob_00b7e6b4(const Hn_00b7e6b4& o) : Bo_00b7e6b4(o), m(this) {} };
int f_00b7e6b4(void* c, Ob_00b7e6b4** out, const char* s) { Hn_00b7e6b4 h(al(s)); *out = new Ob_00b7e6b4(h); return 0; }
// as ._Z10f_00b7e6b4PvPP11Ob_00b7e6b4PKc 00b7e6b4
