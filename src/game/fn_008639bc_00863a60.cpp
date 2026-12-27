#include "wkc2.h"
extern "C" void stub_any();
extern "C" void __attribute__((noinline)) stub_00863678(void* p) { stub_any(); }
extern "C" void __attribute__((noinline)) stub_008627a4(void* p) { __asm__(""); }
typedef void* __attribute__((may_alias)) vptr;
extern "C" int fn_00bc8af0(void*, const void*, int);
extern char vt_0135dbe0[];
#define AI __attribute__((always_inline))
extern char vt_00863a60[];
struct A_00863a60 { vptr vp; char name[31]; u8 z; char p[120]; u8 f156; char q[2399]; u32 f2556; char r[4]; u32 f2564; char s[92]; u8 f2660; char u; u16 f2662; };
struct A2_00863a60 { vptr vp; char name[31]; u8 z; char p[120]; u8 f156; char q[2399]; u32 f2556; char r[4]; u32 f2564; char s[92]; u8 f2660; char u; u16 f2662; };
static inline A2_00863a60* tp(A_00863a60* p) { return (A2_00863a60*)p; }
struct Cb_00863a60 { AI Cb_00863a60(A_00863a60* a) { a->vp = vt_0135dbe0; tp(a)->vp = vt_00863a60; fn_00bc8af0(a->name, "CMenu_Shop_ItemList", 32); } AI ~Cb_00863a60() { FIELD(void*, this, 0) = vt_0135dbe0; } };
struct Cu_00863a60 : Cb_00863a60 { static void* operator new(__SIZE_TYPE__, void* p) { return p; } AI Cu_00863a60(A_00863a60* a) : Cb_00863a60(a) {
tp(a)->z = 0;
a->f156 = 0;
tp(a)->f2564 = 0;
tp(a)->f2556 = 0;
a->f2660 = 0;
tp(a)->f2662 = 0;
stub_00863678((void*)this); stub_008627a4((void*)this);
} };
extern "C" void fn_00863a60(A_00863a60* a) { new ((void*)a) Cu_00863a60(a); }
