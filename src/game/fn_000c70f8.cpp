#include "wkc2.h"
extern "C" void stub_any();
extern "C" void* fn_00bc47f0(void*, int);
extern "C" u32 fn_00bc48c0(void*, void*);
#include "wkc2_ref.h"
static inline char* at(RefItem& i) { return (char*)(*(int*)i.a.p + i.k); }
extern "C" __attribute__((noinline)) Ref<1> stub_000c5f88(void* a, void* b) { stub_any(); return Ref<1>(); }
static inline bool nul(Ref<1>& r) { return r.p == 0; }
extern "C" u32 fn_000c70f8(void* a, void* b) { Ref<1> r = stub_000c5f88(a, b); u32 v = 0; if (nul(r)) return 0; { char* x = at(r.p->e[0]); v = fn_00bc48c0(x, fn_00bc47f0(x, 0)); } return v; }
