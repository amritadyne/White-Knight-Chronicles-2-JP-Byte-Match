#include "wkc2.h"
struct R { u32 a; u32 key; char c[84]; };
struct G { char p0[244]; R* list; char pf8[4]; int n; };
extern G* M;
static inline R& at(int i) { return M->list[i]; }

extern "C" { static __attribute__((noinline)) bool stub_0045e48c(G* m) { bool r; __asm__ volatile ("" : "=r"(r) : "r"(m)); return r; }
int fn_00462968() { G* m = M; if (!stub_0045e48c(m)) return 0; R t, t_2; int lo = 0; int hi = m->n - 1; u8 sw; do { sw = false; { R* p = &(&M->list[0])[lo]; R* q = p + 1; for (int i = lo + 1; i <= hi; i++) { if (p->key >= q->key) { __builtin_memcpy(&t, p, sizeof(R)); __builtin_memcpy(p, q, sizeof(R)); __builtin_memcpy(q, &t, sizeof(R)); sw = true; } p = q; q++; } } if (!sw) break; hi--; sw = false; { R* p = &M->list[hi]; R* q = p - 1; for (int j = hi - 1; j >= lo; j--) { if (q->key >= p->key) { __builtin_memcpy(&t_2, q, sizeof(R)); __builtin_memcpy(q, p, sizeof(R)); __builtin_memcpy(p, &t_2, sizeof(R)); sw = true; } p = q; q--; } } lo++; } while (sw); return 1; }

}
