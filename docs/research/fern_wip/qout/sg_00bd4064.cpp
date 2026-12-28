// Looks a block up and hands it on with its payload.
#include "wkc2.h"
struct A { virtual void a0(); virtual void a1(); virtual void a2(); virtual u32 g(void* p); virtual void h(); virtual int s(u32 x, void* p); };
extern "C" int fn_00bd4064(A* a, char* p) { return a->s(a->g(p), p + 24); }
