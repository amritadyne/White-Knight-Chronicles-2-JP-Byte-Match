extern "C" void stub_any();
#include "wkc2.h"
extern "C" void stub_any();
extern "C" { int fn_0105af08(void*, unsigned long long); int fn_0105af28(void*); void* fn_00c61740(void*, const char*); void* fn_00c6d290(void*, int); void* fn_00c6c998(void*, u32); void* fn_00c6b7a8(void*); }
extern char co[] __asm__("lbl_01552ac0");
#define ASS(e, fl, ln) fn_00c61740(fn_00c6d290(fn_00c61740(fn_00c61740(fn_00c61740(fn_00c61740(fn_00c61740(fn_00c61740(fn_00c61740(co, "************Debug assertion Failure************\n"), "Equation [ "), e " ]\n"), "File [ "), fl), " ]\n"), "Line [ "), ln), " ]\n")
struct Sf_00b7b0e8 { u32 x; u8 b4, b5; u32 w8, w12; u16 h16, h18; u8 b20, b21; };
struct Pp_00b7b0e8 { u32 z[24]; u32 z2[2]; Sf_00b7b0e8* a[4]; };
struct T_00b7b0e8 { u32 z[23]; Pp_00b7b0e8* p; u32 z3[150]; Sf_00b7b0e8 s[4]; };
void f_00b7b0e8(T_00b7b0e8* t, u32 i, const Sf_00b7b0e8* s) { if (!(i < 4)) { ASS("index < CELL_GCM_MRT_MAXCOUNT", "d:/project/PS3/lv5lib/level5_lib310/engine/build_mxlib/mxlib/source/mx_renderengine.cpp", 2565); for (;;) {} } if (s) { Sf_00b7b0e8& d = t->s[i]; d.b4 = s->b4; d.b5 = s->b5; d.w8 = s->w8; d.w12 = s->w12; d.h16 = s->h16; d.h18 = s->h18; d.b20 = s->b20; d.b21 = s->b21; t->p->a[i] = &d; } else t->p->a[i] = 0; }
// as ._Z10f_00b7b0e8P10T_00b7b0e8jPK11Sf_00b7b0e8 00b7b0e8
