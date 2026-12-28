#include "wkc2.h"
struct Pr { u32 a, b; Pr() { a = 0; b = 0; } }; struct Ar { Pr* d; int n; u32 c; Ar(Pr* p, int k, u32 m) : d(p), n(k), c(m) { } }; struct FA : Ar { Pr e[128]; FA() : Ar(e, 0, 128 | 0x80000000) { } }; struct S { u32* vt; u32 z[3]; FA a; }; inline void* operator new(u32, void* p) throw() { return p; } extern "C" { extern u32 g_0093aa18_0[]; }
extern "C" {
extern "C" void fn_0093aa18(S* s) { s->vt = g_0093aa18_0; new (&s->a) FA; }
}
