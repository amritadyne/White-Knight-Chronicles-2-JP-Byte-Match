#include "wkc2.h"
#include "wkc2.h"
struct D5 { int z; s16* id; int z1[2]; int n; }; struct O5 { O5() {} int z[2]; void* k; }; struct M5 { M5() {} int z[2]; O5** o; int z1[5]; int* ix; int z2[2]; D5* d; }; inline O5* ob(M5* m, u64 i) { int k = ((m->ix[i])); O5* o; o = 0; if (k >= 0) o = m->o[k]; return o;} extern "C" { void* fn_00096b70(); void fn_00bc3a20(void*); void fn_00bc3a40(void*); int fn_00bc4320(M5*, void*, int); }
struct S { bool p0[8]; int a; u8 on; char p1[79]; M5* m; bool p2[8]; u32 b, c; };
extern "C" { static void __attribute__((noinline)) stub_000ace00(O5* p0) { __asm__ volatile ("" : : "r"(p0)); } }
extern "C" void fn_000ad0a4(S* s) { if (s->m == 0) return; fn_00bc3a20(fn_00096b70()); if (!((s->m->o[0]) && (s->m->o[0])->k)) { for (int i = 0; i < s->m->d->n; ++i) stub_000ace00(ob(s->m, i)); s->on = 0; fn_00bc4320(s->m, fn_00096b70(), 1); } fn_00bc3a40(fn_00096b70());}
