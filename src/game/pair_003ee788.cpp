#include "wkc2.h"
struct W1 { char p[108]; struct T3* k108; char q[16]; struct D8* k128; }; struct T3 { u32 a, b; struct T1* k8; }; extern W1* g_014a54b8;
struct T1 { char p[76]; struct M* k76; }; struct E { char p[4]; u32 k4; u8 k8, k9; }; struct S { char p[22]; u16 k22; u16 n() { return k22; } };
struct X { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void* v4(); virtual void v5(); virtual void v6(); virtual u8 v7();  };
extern "C" E* fn_00468b64(M*, void*, int);
extern "C" static X* __attribute__((noinline, pure)) stub_003e447c(S* p0, u16 p1) { X* r; __asm__ ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
extern "C" u32 fn_003ee788(S* s, u8 f) { T3* t = g_014a54b8->k108; if (!t) return 0; T1* u = t->k8; if (!u) return 0; M* m = u->k76; if (!m) return 0; for (int i = 0; i < s->k22; i++) { X* x = stub_003e447c(s, i); if (x && x->v7()) { E* e = fn_00468b64(m, x->v4(), 0); if (e && e->k8 == 32) { if (e->k9 == 9 || (f && e->k9 == 11)) return e->k4; } } } return 0; }
