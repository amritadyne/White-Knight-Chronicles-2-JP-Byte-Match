#include "wkc2.h"
struct D { char p[404]; u32 w; }; struct D1 : D { }; struct X { u32 z; void* v; }; struct O; struct S { char f0[36]; O* o; char f1[380]; int k420; u32 k424; u32 k428, k432; char f2[24]; u32 k460; char f3[520]; int k984; u16 h988; }; extern "C" { extern int g_011aff30; u32 fn_00bc86f0(int*, const char*, int, int, int, int); u32 fn_008f5b1c(O*, u32); int fn_00bc8660(D*, u32, u32, int, u32, int); void fn_00bc8110(D*, u32, u32, int, bool); int fn_008f5a0c(O*, u32); void fn_008fe84c(O*, D*, u32, int, u16, u16, int, int, int*); }
extern "C" static u32 __attribute__((noinline)) stub_0090589c(S* p0, u16 p1) { u32 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
extern "C" static void __attribute__((noinline)) stub_00906bb8(S* p0, D1* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
extern "C" static void __attribute__((noinline)) stub_00905a58(S* p0, D1* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
struct LH { D1* d; };
extern "C" void fn_00907544(S* s, D1* d) { D* e_ = d; u32 w = d->w; LH l_; l_.d = d; u32 t = 0; switch (s->k460) {case 0: s->k420 = 0; t = fn_00bc86f0(&g_011aff30, "dio_lay_tab_00", 0, -1, 0, 0); break;  case 1: s->k420 = 1; t = fn_00bc86f0(&g_011aff30, "dio_lay_tab_01", 0, -1, 0, 0); break;  case 2: s->k420 = 2; t = fn_00bc86f0(&g_011aff30, "dio_lay_tab_02", 0, -1, 0, 0); break;  case 3: s->k420 = 3; t = fn_00bc86f0(&g_011aff30, "dio_lay_tab_03", 0, -1, 0, 0); break;  case 4: s->k420 = 4; t = fn_00bc86f0(&g_011aff30, "dio_lay_tab_04", 0, -1, 0, 0); break; }
fn_00bc8660(e_, w, 72, 0, fn_008f5b1c(s->o, t), 0);
for (int i = 0; i < 5; i++) { bool n = s->k460 != i; u32 a = s->k428 + i, z = s->k432 + i; fn_00bc8110(e_, w, a, 1, n); fn_00bc8110(e_, w, z, 1, !n); }
O* o = s->o; int k_ = stub_0090589c(s, s->k460); u16 hh = s->h988; int aa = fn_008f5a0c(o, k_); D1* e2 = (D1*)l_.d; fn_008fe84c(o, e_, w, 10, hh, aa, 114, 113, &s->k984); stub_00906bb8(s, (D1*)e2); stub_00905a58(s, (D1*)e2); }
