#include "wkc2.h"
struct K { char p[24]; int id; }; struct S { char p[272]; K k; char q[56]; int m; }; extern "C" { extern void* g_008dc2ec_0; int fn_00bc8ea0(void*, K*); int fn_00bc8ac0(void*); } extern "C" static void __attribute__((noinline)) stub_008dbd48(S* p0, int p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
 inline bool ok(K* k) { return k->id != -1 && fn_00bc8ac0((void*)k->id); } inline int add(K* k, void* o) { if (ok(k) && k->id != -1) return -1; k->id = fn_00bc8ea0(o, k); return k->id; }
extern "C" {
extern "C" void fn_008dc2ec(S* s) { s->m = add(&s->k, g_008dc2ec_0); stub_008dbd48(s, 1); }
}
