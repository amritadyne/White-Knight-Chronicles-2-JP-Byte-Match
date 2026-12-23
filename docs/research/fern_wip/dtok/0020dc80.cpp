extern "C" void stub_any();
#include "wkc2_ref.h"

extern "C" void fn_00032f00(u32);
extern "C" void fn_00032e9c(u32);
struct P { u32* p; void free() { if (p) { fn_00032f00(*p); p = 0; } } P() { p = 0; } P(const P& o) { p = o.p; if (p) fn_00032e9c(*p); } ~P() { free(); } P& operator=(const P& o) { if (this != &o) { free(); p = o.p; if (p) fn_00032e9c(*p); } return *this; } };
struct Qk { char p[44]; u32 k; };
struct T { char p[32]; P q; };
extern "C" { u8 fn_00bf38d4(const P&); void* fn_002035e4(u32, void*, const P&); }
extern "C" int __attribute__((noinline)) stub_0020cb44(T*, u32) { stub_any(); return 0; }
extern "C" void* fn_0020dc80(T* t, void* a, const P& b) { if (fn_00bf38d4(b)) return 0; if (stub_0020cb44(t, ((Qk*)*b.p)->k)) return 0; P q(t->q); return fn_002035e4(*q.p, a, P(b)); }
// as .fn_0020dc80 0020dc80
