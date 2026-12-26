#include "wkc2.h"
extern "C" void stub_any();
#include "wkc2_ref.h"
extern "C" __attribute__((noinline)) Ref<1> stub_000c5f88(void* a, const char* b) { stub_any(); return Ref<1>(); }
static inline bool nul(Ref<1>& r) { return r.p == 0; }
struct A { char p[72]; Ref<1> r; };
extern "C" Ref<1> fn_000c8008(A* t) { Ref<1> r(t->r); if (nul(r)) { r = stub_000c5f88(t, "debug_error"); t->r = r; } return r; }
