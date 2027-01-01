#include "wkc2.h"
#include "wkc2_vmath.h"
extern "C" { extern u32 g_any;
void __attribute__((noinline)) stub_0090e9f4(void* a) { g_any++; }
void* fn_00bc80a0(void*, int, u32) throw();}

extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); }
struct Cb { char n[31]; u8 z; Cb() {} virtual ~Cb() {} virtual void k(); void nm(const char* s) { fn_00bc8af0(n, s, 32); z = 0; } };
struct S16 { char s[15]; u8 z; void clr() { __builtin_memset(this, 0, 16); } }; struct SS { s16 a[5]; char c[1536]; u8 f; S16 b; }; struct D_0090eb5c : Cb { SS s; char p[110]; u8 b; int c; D_0090eb5c(); virtual ~D_0090eb5c(); virtual void k(); };
D_0090eb5c::D_0090eb5c() { SS* q_ = &s; SS& q = *q_;
for (int i = 0; i < 5; i++) q.a[i] = 0;
q.f = 0;
q.b.clr();
fn_00bc80a0(q.c, 0, 1536); nm("CMenu_GeoramaEdit_CmnParamWin"); b = 0; stub_0090e9f4(this); c = 700; }
