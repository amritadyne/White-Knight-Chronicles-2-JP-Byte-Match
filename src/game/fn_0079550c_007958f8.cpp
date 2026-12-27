#include "wkc2.h"
extern "C" void stub_any();
extern "C" void __attribute__((noinline)) stub_007951b0(void* p) { stub_any(); }
extern "C" void __attribute__((noinline)) stub_00795294(void* p) { __asm__(""); }
typedef void* __attribute__((may_alias)) vptr;
extern "C" int fn_00bc2f10(void*, const void*, int);
extern char vt_0135dbe0[];
#define AI __attribute__((always_inline))
extern char vt_007958f8[];
struct A_007958f8 { vptr vp; char name[31]; u8 z; char p[264816]; u16 f2708, f2710, f2712, f2714; char q[9]; u8 f2725; char r[6]; u32 f2732; };
struct A2_007958f8 { vptr vp; char name[31]; u8 z; char p[264816]; u16 f2708, f2710, f2712, f2714; char q[9]; u8 f2725; char r[6]; u32 f2732; };
static inline A2_007958f8* tp(A_007958f8* p) { return (A2_007958f8*)p; }
struct Cb_007958f8 { AI Cb_007958f8(A_007958f8* a) { a->vp = vt_0135dbe0; tp(a)->vp = vt_007958f8; fn_00bc2f10(a->name, "CMenu_GeoNet_GuildMain", 32); } AI ~Cb_007958f8() { FIELD(void*, this, 0) = vt_0135dbe0; } };
struct Cu_007958f8 : Cb_007958f8 { static void* operator new(__SIZE_TYPE__, void* p) { return p; } AI Cu_007958f8(A_007958f8* a) : Cb_007958f8(a) {
tp(a)->z = 0;
tp(a)->f2725 = 0;
a->f2708 = 0;
tp(a)->f2710 = 0;
a->f2712 = 0;
tp(a)->f2714 = 0;
tp(a)->f2732 = 46;
stub_007951b0((void*)this); stub_00795294((void*)a);
} };
extern "C" void fn_007958f8(A_007958f8* a) { new ((void*)a) Cu_007958f8(a); }
