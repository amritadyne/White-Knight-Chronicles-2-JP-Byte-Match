#include "wkc2.h"
struct M { short i; char p[3]; u8 k; u8 on; char z; }; struct E { char p[8]; u16 id; char q[18]; }; struct Q { char p[17972]; E e[80]; M m[80]; }; struct S { Q* q; };
extern "C" {
extern "C" E* fn_005772ec(S* s, int id, int k) { Q* q = s->q; for (int i = 0; i < 80; i++) { M* m = &q->m[i]; if (m->on && m->k == k) { E* e = &q->e[m->i]; if (({ u32 y_ = id; y_; }) == e->id) return e; } } return 0; }
}
