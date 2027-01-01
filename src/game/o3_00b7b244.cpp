extern "C" void stub_any();
#include "wkc2.h"
extern "C" void stub_any();
extern "C" { int fn_0105af08(void*, unsigned long long); int fn_0105af28(void*); void* fn_00c61740(void*, const char*); void* fn_00c6d290(void*, int); void* fn_00c6c998(void*, u32); void* fn_00c6b7a8(void*); }
extern char co[] __asm__("lbl_01552ac0");
#define ASS(e, fl, ln) fn_00c61740(fn_00c6d290(fn_00c61740(fn_00c61740(fn_00c61740(fn_00c61740(fn_00c61740(fn_00c61740(fn_00c61740(co, "************Debug assertion Failure************\n"), "Equation [ "), e " ]\n"), "File [ "), fl), " ]\n"), "Line [ "), ln), " ]\n")
struct Ct_00b7b244 { u32* beg; u32* end; u32* cur; int (*cb)(Ct_00b7b244*, u32); };
struct Ob_00b7b244 { u32 z[5]; Ct_00b7b244* c; };
extern "C" u32 fn_00b76758(Ob_00b7b244*);
static inline void ret(Ct_00b7b244* c) { if (c->cur + 1 > c->end) { if (c->cb(c, 1) != 0) return; } { c->cur[0] = 0x20000; c->cur++; } }
void f_00b7b244(void* a, Ob_00b7b244* o) { ret(o->c); if (!(fn_00b76758(o) > 256)) { ASS("pCmd->GetRemainSize() > 256", "d:/project/PS3/lv5lib/level5_lib310/engine/build_mxlib/mxlib/source/mx_renderengine.cpp", 2010); for (;;) {} } }
// as ._Z10f_00b7b244PvP11Ob_00b7b244 00b7b244
