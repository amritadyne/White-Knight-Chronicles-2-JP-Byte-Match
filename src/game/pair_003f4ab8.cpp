#include "wkc2.h"
extern "C" struct E { char p[196]; }; struct Q { char p[38474]; E e[20]; }; struct S { int z; Q* q; }; extern "C" E* fn_003f4ab8(S* s, u32 i) { if (s->q && i < 20) return &s->q->e[i]; return 0; }
