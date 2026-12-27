#include "wkc2.h"
struct T { char p[12]; u16 h; }; struct Q { T** p; }; struct S { char p[14]; u8 k; };
extern "C" char* fn_001c37e4(S* s) { if (!s->k) return 0; int o = s->k; Q* q = (Q*)((char*)s + o); if (!q) return 0; T* t = *q->p; return (char*)t + t->h; }
