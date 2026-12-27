#include "wkc2.h"
struct Q;
struct R { u32 a; u32 key; u32 c, d; };
static inline void swp(R* x, R* y) { R t; __builtin_memcpy(&t, x, sizeof(R)); __builtin_memcpy(x, y, sizeof(R)); __builtin_memcpy(y, &t, sizeof(R)); }
struct G { char p_0[92]; Q* ok; char p_dc[4]; int n; int xx; R* list; };
extern G* M;
extern "C" int fn_00474bf8() { if (!M->ok) return 0; if (!M->list) return 0; if (!M->n) return 0; int lo = 0; int hi = M->n - 1; u8 sw; do { sw = false; { R* p = &M->list[lo]; R* q = p + 1; for (int i = lo + 1; i <= hi; i++) { if (p->key >= q->key) { R t; __builtin_memcpy(&t, p, 16); __builtin_memcpy(p, q, 16); __builtin_memcpy(q, &t, 16); sw = true; } p = q; q++; } } if (!sw) break; hi--; sw = false; { R* p = &M->list[hi]; R* q = p - 1; for (int j = hi - 1; j >= lo; j--) { if (q->key >= p->key) { R t; __builtin_memcpy(&t, q, 16); __builtin_memcpy(q, p, 16); __builtin_memcpy(p, &t, 16); sw = true; } p = q; q--; } } lo++; } while (sw); ((int*)M)[1] = 0; return 1; }
