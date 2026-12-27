#include "wkc2.h"
extern "C" void* memset(void*, int, __SIZE_TYPE__) __asm__("fn_00bc80a0");
extern "C" void stub_any();
extern "C" void __attribute__((noinline)) stub_0086f3b8(void* p) { stub_any(); }
typedef void* __attribute__((may_alias)) vptr;
extern "C" int fn_00bc8af0(void*, const void*, int);
extern char vt_0135dbe0[];
#define AI __attribute__((always_inline))
extern char vt_0086fa58[];
struct A_0086fa58 { vptr vp; char name[31]; u8 z; char p[96]; u32 f132; char q[12]; u32 b0 : 1, x1 : 7, b8 : 4, x12 : 1, b13 : 3, x16 : 1, b17 : 1, x18 : 14; u16 f152; char r[234]; char buf[256]; };
struct A2_0086fa58 { vptr vp; char name[31]; u8 z; char p[96]; u32 f132; char q[12]; u32 b0 : 1, x1 : 7, b8 : 4, x12 : 1, b13 : 3, x16 : 1, b17 : 1, x18 : 14; u16 f152; char r[234]; char buf[256]; };
static inline A2_0086fa58* tp(A_0086fa58* p) { return (A2_0086fa58*)p; }
struct Cb_0086fa58 { AI Cb_0086fa58(A_0086fa58* a) { a->vp = vt_0135dbe0; tp(a)->vp = vt_0086fa58; fn_00bc8af0(tp(a)->name, "CMenu_Shop_Main", 32); } AI ~Cb_0086fa58() { FIELD(void*, this, 0) = vt_0135dbe0; } };
struct Cu_0086fa58 : Cb_0086fa58 { static void* operator new(__SIZE_TYPE__, void* p) { return p; } AI Cu_0086fa58(A_0086fa58* a) : Cb_0086fa58(a) {
tp(a)->z = 0;
a->b0 = 0;
stub_0086f3b8((void*)this);
a->b8 = 0;
a->b13 = 0;
a->f132 = 0;
a->f152 = 0;
memset(a->buf, 0, 256);
a->b17 = 0;
} };
extern "C" void fn_0086fa58(A_0086fa58* a) { new ((void*)a) Cu_0086fa58(a); }
