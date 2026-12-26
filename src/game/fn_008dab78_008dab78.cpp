#include "wkc2.h"
extern "C" void stub_any();
extern "C" void __attribute__((noinline)) stub_008daac4(void* p) { stub_any(); }
typedef void* __attribute__((may_alias)) vptr;
extern "C" int fn_00bc8af0(void*, const void*, int);
extern char vt_0135dbe0[];
#define AI __attribute__((always_inline))
extern char vt_008dab78[];
struct A_008dab78 { vptr vp; char name[31]; u8 z; char p[88]; u32 f124; char q[4]; u32 b : 1, c : 31; };
struct A2_008dab78 { vptr vp; char name[31]; u8 z; char p[88]; u32 f124; char q[4]; u32 b : 1, c : 31; };
static inline A2_008dab78* tp(A_008dab78* p) { return (A2_008dab78*)p; }
struct Cb_008dab78 { AI Cb_008dab78(A_008dab78* a) { a->vp = vt_0135dbe0; tp(a)->vp = vt_008dab78; fn_00bc8af0(tp(a)->name, "CDispImageMenu_Main", 32); } AI ~Cb_008dab78() { FIELD(void*, this, 0) = vt_0135dbe0; } };
struct Cu_008dab78 : Cb_008dab78 { static void* operator new(__SIZE_TYPE__, void* p) { return p; } AI Cu_008dab78(A_008dab78* a) : Cb_008dab78(a) {
tp(a)->z = 0;
a->f124 = 0;
a->b = 0;
stub_008daac4((void*)this);
} };
extern "C" void fn_008dab78(A_008dab78* a) { new ((void*)a) Cu_008dab78(a); }
