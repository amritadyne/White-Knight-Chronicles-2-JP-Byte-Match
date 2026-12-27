#include "wkc2.h"
struct E { int k; int v; }; struct S { int z; E e[32]; u16 n; s16 idx(int k) { for (int i = 0; i < n; i++) if (e[i].k == k) return i; return -1; } };
extern "C" E* fn_0030f760(S* s, int k) { if (!s->e[0].k) return 0; int i = s->idx(k); if (i != -1) return (E*)((u32)s->e + i * 8); return 0; }
