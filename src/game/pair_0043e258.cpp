#include "wkc2.h"
struct E { u32 h; char p[44]; }; struct R { u32 z[2]; u32 n; char* d; }; struct S { R* r; u32 y; u32 n; bool on; char q[7]; void* o; }; extern "C" u32 fn_00033138(void*, u32, int);
extern "C" {
extern "C" bool fn_0043e258(S* s) { if (s->on) return 0; R* r = s->r; for (u32 i = 0; i < s->n; i++, r++) { E* e = (E*)(r->d + 40); for (u32 j = 0; j < r->n; j++, e++) e->h = fn_00033138(s->o, e->h, 1); } s->on = 1; return 1; }
}
