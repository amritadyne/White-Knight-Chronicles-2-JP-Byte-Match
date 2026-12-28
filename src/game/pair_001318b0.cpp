#include "wkc2.h"
extern "C" void* fn_00bc2f30(void*, int, int); struct E { int k; char p[576]; }; struct S { char p[636]; E e[60]; };
extern "C" {
extern "C" static inline E* get(S* s) { for (int i = 0; i < 60; i++) if (s->e[i].k == 0) return &s->e[i]; return 0; } E* fn_001318b0(S* s) { E* e = get(s); if (!e) return e; fn_00bc2f30(e, 0, 580); return e; }
}
