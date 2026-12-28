#include "wkc2.h"
struct E { char p[56]; u16 id; char q[18]; u32 on; u32 y; }; struct S { u32 z; E* e; u16 n; };
extern "C" {
extern "C" E* fn_001527c4(S* s, int k) {  int he0_ = s->n; if (he0_ > 0 && s->e) for (int i = 0; i < he0_; i++) if (s->e[i].on && s->e[i].id == k) return &s->e[i]; return 0;  }
}
