#include "wkc2.h"
struct Y; struct N { char p[404]; Y* k404; };
extern "C" void fn_00053060(N*, Y*, u32);
struct S { char p[192]; u32 k192, k196, k200, k204, k208; char p1[92]; union { u64 q; struct { u64 a:49, f15:1, b:14; }; }; char p2[512]; int k824; };
extern "C" void fn_00659ae0(S* s, N* n) { if (n) { Y* y = n->k404; s->f15 = 0; if (s->k824 > 0) fn_00053060(n, y, s->k192); if (s->k824 > 2) for (int i = 0; i < 2; i++) fn_00053060(n, y, s->k208 + i); if (s->k824 > 3) for (int i = 0; i < 3; i++) fn_00053060(n, y, s->k200 + i); if (s->k824 > 4) for (int i = 0; i < 5; i++) fn_00053060(n, y, s->k204 + i); s->k824 = 0; } }
