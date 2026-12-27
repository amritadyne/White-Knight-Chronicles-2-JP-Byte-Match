#include "wkc2.h"
struct E { char p[56]; }; struct T { E e[16]; }; struct U { char p[84]; E e[16]; }; struct S { int z; T* a; U* b; };
extern "C" void* fn_004129fc(S* s, int i) { if (!s->a) return 0; if (!s->b) return 0; if (i >= 0) { if (i <= 12) return &s->a->e[i]; if (i <= 14) return &s->b->e[i]; } return 0; }
