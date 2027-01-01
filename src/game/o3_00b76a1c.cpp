#include "wkc2.h"
extern "C" void stub_any();
extern "C" { int fn_0105af08(void*, unsigned long long); int fn_0105af28(void*); void* fn_00c61740(void*, const char*); void* fn_00c6d290(void*, int); void* fn_00c6c998(void*, u32); void* fn_00c6b7a8(void*); }
extern char co[] __asm__("lbl_01552ac0");
#define ASS(e, fl, ln) fn_00c61740(fn_00c6d290(fn_00c61740(fn_00c61740(fn_00c61740(fn_00c61740(fn_00c61740(fn_00c61740(fn_00c61740(co, "************Debug assertion Failure************\n"), "Equation [ "), e " ]\n"), "File [ "), fl), " ]\n"), "Line [ "), ln), " ]\n")
extern "C" void* fn_00bc8580(void*, const void*, u32);
struct Ct_00b76a1c { u32 beg, end, cur; }; struct Ob_00b76a1c { u32 z[5]; Ct_00b76a1c* c; inline u32 b() const { return c->beg; } inline u32 rem() const { return c->end - c->beg; } inline u32 use() const { return c->cur - c->beg; } };
struct Ob_tw_00b76a1c : Ob_00b76a1c {};
void f_00b76a1c(Ob_tw_00b76a1c* d, Ob_00b76a1c* s) { u32 n = s->use(); Ob_00b76a1c* d_q = d; if ((d->rem()) >= n) { fn_00bc8580((void*)(d_q->c->beg), (void*)(s->c->beg), n); return; } ASS("GetSize() >= p_cmd->GetUsedSize()", "d:/project/PS3/lv5lib/level5_lib310/engine/build_mxlib/mxlib/source/mx_command.cpp", 29); for (;;) {} }
// as ._Z10f_00b76a1cP14Ob_tw_00b76a1cP11Ob_00b76a1c 00b76a1c
