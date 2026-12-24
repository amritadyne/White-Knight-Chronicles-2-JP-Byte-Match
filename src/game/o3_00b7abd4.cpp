extern "C" void stub_any();
#include "wkc2.h"
extern "C" void stub_any();
struct Rs_00b7abd4 { u32 z[3]; int rc; };
extern "C" { void fn_00b89af8(void*); void* fn_00c61740(void*, const char*); void* fn_00c6b7a8(void*); Rs_00b7abd4* fn_00b7bf50(const char*, u32); Rs_00b7abd4* fn_00b89d40(void*, const char*, u32); }
void* operator new(__SIZE_TYPE__) __asm__("fn_00bc8b30"); void operator delete(void*) __asm__("fn_00bc8190");
extern char co[] __asm__("lbl_01552ac0"); struct Mg_00b7abd4 { char z[80]; char m[4]; }; Mg_00b7abd4 mg __asm__("lbl_01551208");
struct Hn_00b7abd4 { Rs_00b7abd4* p; inline Hn_00b7abd4() : p(0) {} inline Hn_00b7abd4(Rs_00b7abd4* r) : p(r) { if (p) p->rc++; } inline Hn_00b7abd4(const Hn_00b7abd4& o) : p(o.p) { if (p) p->rc++; } inline ~Hn_00b7abd4() { fn_00b89af8(this); } inline Hn_00b7abd4& operator=(const Hn_00b7abd4& o) { if (this != &o) { fn_00b89af8(this); p = o.p; if (p) p->rc++; } return *this; } };
#define LOG fn_00c6b7a8(fn_00c61740(co, "[mx] (error) host memory allocation failure"))
extern "C" { void fn_00b768c0(void*); void fn_00b84464(void*, void*); }
static inline Rs_00b7abd4* al(const char* s) { Rs_00b7abd4* r = fn_00b89d40(mg.m, s, 128); if (!r) LOG; return r; }
struct Sf_00b7abd4 { inline Sf_00b7abd4() {} virtual void v0(); u8 b4, b5; u32 w8, w12; u16 h16, h18; u8 b20, b21; };
struct Six_00b7abd4 { u32 a, b, c, d, e, f; };
struct Tb_00b7abd4 { Hn_00b7abd4 h; inline Tb_00b7abd4() {} virtual void v0(); };
struct T_00b7abd4 : Tb_00b7abd4 { Sf_00b7abd4* p8; u32 w12, w16; bool b20, b21; int* p24; int* p28; Six_00b7abd4 s; inline T_00b7abd4() : p8(0), w12(0), w16(0), b20(0), b21(0), p24(0), p28(0) {} virtual void v0(); inline void cp(const T_00b7abd4& o) { h = o.h; b20 = o.b20; b21 = o.b21; w12 = o.w12; w16 = o.w16; p24 = o.p24; if (p24) ++*p24; p28 = o.p28; if (p28) ++*p28; s = o.s; if (o.p8) { p8 = new Sf_00b7abd4; p8->b4 = o.p8->b4; p8->b5 = o.p8->b5; p8->h18 = o.p8->h18; p8->b20 = o.p8->b20; p8->w8 = o.p8->w8; p8->w12 = o.p8->w12; p8->b21 = o.p8->b21; p8->h16 = o.p8->h16; } } };
void f_00b7abd4(void* c, T_00b7abd4** out, const T_00b7abd4* s) { T_00b7abd4* t = new T_00b7abd4; t->cp(*s); *out = t; }
// as ._Z10f_00b7abd4PvPP10T_00b7abd4PKS0_ 00b7abd4
