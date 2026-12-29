#include "wkc2.h"
struct W1 { char p[16]; float k16; char p1[88]; struct T3* k108; char p2[8]; struct M120* k120; u32 z; struct D8* k128; char q2[20]; struct M152* k152; }; struct T3 { u32 a, b; struct T1* k8; }; extern W1* g_014a54b8;
struct E { char p[64]; }; struct M { char p[112]; E* k112; int k116; }; struct T1 { char p[124]; M* k124; }; struct S { char p[332]; char k332[4]; };
extern "C" void* fn_00096b70();
extern "C" void fn_00bc3a20(void*);
extern "C" void fn_00bc3a40(void*);
extern "C" int fn_004acebc(M*);
extern "C" E* fn_004acf50(M*);
extern "C" int fn_004accf4(M*);
extern "C" E* fn_004acd88(M*);
extern "C" static void __attribute__((noinline)) stub_0052bca0(void* p0, E* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
extern "C" bool fn_0052c254(S* s, int f) { M* m = g_014a54b8->k108->k8->k124; if (!m) return false; void* q = s->k332; fn_00bc3a20(fn_00096b70()); if (f & 1) { int n = fn_004acebc(m); E* e = fn_004acf50(m); for (int i = 0; i != n; i++, e++) stub_0052bca0(q, e); } if (f & 2) { int n = fn_004accf4(m); E* e = fn_004acd88(m); for (int i = 0; i != n; i++, e++) stub_0052bca0(q, e); } if (f & 4) { int n = m->k116; E* e = m->k112; for (int i = 0; i != n; i++, e++) stub_0052bca0(q, e); } fn_00bc3a40(fn_00096b70()); return true; }
