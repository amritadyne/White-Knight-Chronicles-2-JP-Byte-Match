extern "C" void stub_any();
#include "wkc2_ref.h"

extern "C" { void fn_00032e9c(void*); void fn_00032f00(void*); }
struct Ph_0021061c { void** p; Ph_0021061c(const Ph_0021061c& o) : p(o.p) { if (p) fn_00032e9c(*p); } Ph_0021061c(void** q, int) : p(q) { if (p) fn_00032e9c(*p); } ~Ph_0021061c() { if (p) { fn_00032f00(*p); p = 0; } } };
extern "C" void** __attribute__((noinline)) stub_0020c524(void*, void*) { stub_any(); return 0; }
struct V1_0021061c { char p[48]; void* k; };
struct Vo_0021061c { V1_0021061c* v; };
struct T_0021061c { char p[32]; void** g; };
extern "C" { u8 fn_00bf3894(Ph_0021061c*); void** fn_002030c0(void*, void*, Ph_0021061c*); }
extern "C" void** fn_0021061c(T_0021061c* t, void* b, Ph_0021061c* o) { if (fn_00bf3894(o)) return 0; void** r = stub_0020c524(t, ((V1_0021061c*)*o->p)->k); if (r) return r; Ph_0021061c g(t->g, 0); return fn_002030c0(*g.p, b, &Ph_0021061c(*o)); }
// as .fn_0021061c 0021061c
