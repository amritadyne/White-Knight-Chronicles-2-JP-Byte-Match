#include "wkc2.h"
struct E { int st; char p[104]; int id; char q[8]; }; struct Q { char p[208]; E e[16]; }; struct S { u32 a, b; Q* q; };
extern "C" {
extern "C" E* fn_003f4944(S* s, int id) { if (id == 0) return 0; Q* q = s->q; if (q == 0) return 0; for (int i = 0; i < 16; i++) { E* e = &q->e[i]; if (({ int y_ = e->id; y_; }) == id && e->st < 0) return e; } return 0; }
}
