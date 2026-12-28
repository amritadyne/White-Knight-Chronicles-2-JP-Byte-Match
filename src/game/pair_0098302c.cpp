#include "wkc2.h"
template<class T, int O> struct FO { char z[O]; T f; };
#define FLD(T, p, o) (((FO<T, o>*)(p))->f)
struct WW; struct W { char z[404]; void* v; }; struct S { int z; }; struct S1; struct S2; struct unk_0098302c_a1; struct unk_0098302c_a2; struct S1 { u32 a0; }; struct S2 { vec a0; };
struct unk_0098302c_a1 { u32 f_0; }; struct unk_0098302c_a2 { vec f_0; }; 
extern "C" {

static void* __attribute__((noinline)) stub_00980458(S* p0, u32 p1) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
extern "C" int fn_0098302c(S* s, S1* a1, S2* a2) { char* t0; int v1; int v2; t0 = (char*)(stub_00980458(s, (u32)(a1->a0))); if (t0 != 0) { if ((FIELD(u32, t0, 0)) != 0) { FLD(vec, FIELD(u32, t0, 0), 1280) = a2->a0; FLD(vec, FIELD(u32, t0, 0), 240) = a2->a0; v1 = (int)(1); } else { v1 = (int)(0); } v2 = (int)(v1); } else { v2 = (int)(0); } return v2; }
}
