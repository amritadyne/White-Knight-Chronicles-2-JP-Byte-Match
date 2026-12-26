#include "wkc2.h"
extern "C" int fn_00bc2f10(void*, const void*, int);
extern "C" void stub_any();
extern "C" void __attribute__((noinline)) stub_006475e0(void* p) { stub_any(); }
extern char vt_base[], vt_00648470[];
typedef void* __attribute__((may_alias)) vptr;
struct A { vptr vp; char name[31]; u8 z; char p[2267-36]; u8 b; };
struct A2 { vptr vp; char name[31]; u8 z; char p[2267-36]; u8 b; };
static inline A2* tp(A* p) { return (A2*)p; }
#define AI __attribute__((always_inline))
struct Cb { AI Cb(A* a) { a->vp = vt_base; tp(a)->vp = vt_00648470; fn_00bc2f10(tp(a)->name, "CMenu_ItemAction", 32); } AI ~Cb() { FIELD(void*, this, 0) = vt_base; } };
struct Cu : Cb { static void* operator new(__SIZE_TYPE__, void* p) { return p; } AI Cu(A* a) : Cb(a) { tp(a)->z = 0; a->b = 0; stub_006475e0(this); } };
extern "C" void fn_00648470(A* a) { new ((void*)a) Cu(a); }
