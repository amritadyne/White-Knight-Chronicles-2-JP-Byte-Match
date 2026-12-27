#include "wkc2.h"
struct S { char p[36]; int a[16][8]; int b[16][8]; };
extern "C" u32 fn_0055e700(S* s, int k) { u32 n = 0; for (u64 i = 0; i != 8; i++) for (int j = 0; j < 16; j++) if (s->a[j][i] == k) { s->a[j][i] = 0; n++; s->b[j][i] = 0;} return n; }
