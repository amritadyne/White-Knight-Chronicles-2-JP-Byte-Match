extern "C" void stub_any();
#include "wkc2_ref.h"

extern "C" void fn_00032f00(u32);
extern "C" void fn_00032e9c(u32);
struct P_0020dc80 { u32* p; void free() { if (p) { fn_00032f00(*p); p = 0; } } P_0020dc80() { p = 0; } P_0020dc80(const P_0020dc80& o) { p = o.p; if (p) fn_00032e9c(*p); } ~P_0020dc80() { free(); } P_0020dc80& operator=(const P_0020dc80& o) { if (this != &o) { free(); p = o.p; if (p) fn_00032e9c(*p); } return *this; } };
struct Qk_0020dc80 { char p[44]; u32 k; };
struct T_0020dc80 { char p[32]; P_0020dc80 q; };
extern "C" { u8 fn_00bf38d4(const P_0020dc80&); void* fn_002035e4(u32, void*, const P_0020dc80&); }
extern "C" int __attribute__((noinline)) stub_0020cb44(T_0020dc80*, u32) { stub_any(); return 0; }
extern "C" void* fn_0020dc80(T_0020dc80* t, void* a, const P_0020dc80& b) { if (fn_00bf38d4(b)) return 0; if (stub_0020cb44(t, ((Qk_0020dc80*)*b.p)->k)) return 0; P_0020dc80 q(t->q); return fn_002035e4(*q.p, a, P_0020dc80(b)); }
// as .fn_0020dc80 0020dc80
