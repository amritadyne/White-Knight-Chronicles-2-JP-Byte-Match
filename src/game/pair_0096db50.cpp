#include "wkc2.h"
struct T { int z; u32 k; char p[92]; void up() { k = (k + 1) & ~1; } }; struct U { char p[160]; u32 f; void on() { f |= 1; } }; struct S { char p[1228]; T t; u32 f; int y[3]; U u; }; extern "C" void fn_00962c98(void*);
extern "C" void fn_0096db50(S* s) { if (s->f & 16) return; T* t = &s->t; fn_00962c98(t); U* u = &s->u; t->k = (t->k + 1) & ~1; u->f |= 1; }
