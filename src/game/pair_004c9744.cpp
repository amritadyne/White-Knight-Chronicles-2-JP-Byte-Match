#include "wkc2.h"
struct C { float r, g, b, a; }; struct S { u32 vt; char p[32]; u32 a, b; C c; int k; }; extern "C" { extern char g_004c9744_0[]; void fn_004c5ecc(S*); }
extern "C" {
extern "C" void fn_004c9744(S* s) { fn_004c5ecc(s); s->b = 0; s->vt = (u32)g_004c9744_0; C* c = &s->c; s->a = 0; c->r = 1.0f; c->a = 1.0f; c->g = 1.0f; c->b = 1.0f; s->k = -1;}
}
