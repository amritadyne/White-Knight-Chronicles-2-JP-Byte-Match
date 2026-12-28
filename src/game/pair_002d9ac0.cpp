#include "wkc2.h"
struct R { u32 b; u32 o; }; struct Q { u32 b; }; struct P { Q* q; }; struct S { u32 z; P* a; u32 y; P* c; };
extern "C" {
extern "C" char* fn_002d9ac0(S* s, u32 i, u32 j) { u32 b = s->c->q->b; R* r = (R*)(i * 8 + b); u32* t = (u32*)(j * 4 + b + r->o); return (char*)(s->a->q->b + *t); }
}
