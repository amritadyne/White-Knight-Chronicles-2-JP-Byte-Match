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
struct Sf { inline Sf() {} virtual void v0(); u8 b4, b5; u32 w8, w12; u16 h16, h18; u8 b20, b21; };
struct Six { u32 a, b, c, d, e, f; };
struct Tb { Hn h; inline Tb() {} virtual void v0(); };
struct T : Tb { Sf* p8; u32 w12, w16; bool b20, b21; int* p24; int* p28; Six s; inline T() : p8(0), w12(0), w16(0), b20(0), b21(0), p24(0), p28(0) {} virtual void v0(); inline void cp(const T& o) { h = o.h; b20 = o.b20; b21 = o.b21; w12 = o.w12; w16 = o.w16; p24 = o.p24; if (p24) ++*p24; p28 = o.p28; if (p28) ++*p28; s = o.s; if (o.p8) { p8 = new Sf; p8->b4 = o.p8->b4; p8->b5 = o.p8->b5; p8->h18 = o.p8->h18; p8->b20 = o.p8->b20; p8->w8 = o.p8->w8; p8->w12 = o.p8->w12; p8->b21 = o.p8->b21; p8->h16 = o.p8->h16; } } };
void f(void* c, T** out, const T* s) { T* t = new T; t->cp(*s); *out = t; }
// as ._Z1fPvPP1TPKS0_ 00b7abd4
