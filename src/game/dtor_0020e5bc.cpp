extern "C" void stub_any();
#include "wkc2_ref.h"

extern "C" { void fn_00032e9c(void*); void fn_00032f00(void*); }
struct Ph_0020e5bc { void** p; Ph_0020e5bc(const Ph_0020e5bc& o) : p(o.p) { if (p) fn_00032e9c(*p); } Ph_0020e5bc(void** q, int) : p(q) { if (p) fn_00032e9c(*p); } ~Ph_0020e5bc() { if (p) { fn_00032f00(*p); p = 0; } } };
extern "C" void** __attribute__((noinline)) stub_0020c374(void*, void*) { stub_any(); return 0; }
struct V1_0020e5bc { char p[48]; void* k; };
struct Vo_0020e5bc { V1_0020e5bc* v; };
struct T_0020e5bc { char p[32]; void** g; };
extern "C" { u8 fn_00bf38b4(Ph_0020e5bc*); void** fn_00202b9c(void*, void*, Ph_0020e5bc*); }
extern "C" void** fn_0020e5bc(T_0020e5bc* t, void* b, Ph_0020e5bc* o) { if (fn_00bf38b4(o)) return 0; void** r = stub_0020c374(t, ((V1_0020e5bc*)*o->p)->k); if (r) return r; Ph_0020e5bc g(t->g, 0); return fn_00202b9c(*g.p, b, &Ph_0020e5bc(*o)); }
// as .fn_0020e5bc 0020e5bc
