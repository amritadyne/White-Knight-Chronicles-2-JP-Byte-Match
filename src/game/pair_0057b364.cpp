#include "wkc2.h"
struct Q { int z; int n; }; struct S { Q* q; }; extern u32 g_0057b364_0[]; static inline u32 get(int n) { if ((u32)n > 31) n = 0; return g_0057b364_0[n]; } static inline int cl(int n) { if ((u32)n > 31) return 0; return n; }
extern "C" u64 fn_0057b364(S* s) { int n = s->q->n; return g_0057b364_0[(u32)n > 31 ? 0 : n]; }
