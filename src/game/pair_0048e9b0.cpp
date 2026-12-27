#include "wkc2.h"
struct Q;
struct R { u32 a, b; u32 key; u32 d; }; struct R2 : R { R2(const R* r) { __builtin_memcpy(this, r, 16); } }; 
static inline void swp(R* x, R* y) { R t; __builtin_memcpy(&t, x, sizeof(R)); __builtin_memcpy(x, y, sizeof(R)); __builtin_memcpy(y, &t, sizeof(R)); }
struct G { char p_0[40]; Q* ok; char p_dc[4]; int n; R* list; };
extern G* M;
extern "C" int fn_0048e9b0() { if (!M->list) return 0; if (!M->n) return 0; if (!M->ok) return 0; R t; int lo = 0; int hi = M->n - 1; u8 sw; do { sw = false; { R* p = &M->list[lo]; R* q = p + 1; for (int i = lo + 1; i <= hi; i++) { if (p->key >= q->key) { __builtin_memcpy(&t, p, 16); __builtin_memcpy(p, q, 16); __builtin_memcpy(q, &t, 16); sw = true; } p = q; q++; } } if (!sw) break; hi--; sw = false; { R* p = &M->list[hi]; R* q = p - 1; for (int j = hi - 1; j >= lo; j--) { if (q->key >= p->key) { R2 t(q); __builtin_memcpy(q, p, 16); __builtin_memcpy(p, &t, 16); sw = true; } p = q; q--; } } lo++; } while (sw); return 1; }
