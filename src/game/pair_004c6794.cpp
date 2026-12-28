#include "wkc2.h"
struct E { u8 a, on; char p[18]; }; struct M { u32 z; u32 k; }; struct S { char p[16]; M** m; E* e; u16 n; char q[6]; u32 c; }; extern "C" { void fn_00bc46a0(void*, u32, int); void fn_00bc46b0(void*, u32, u32); void fn_00bc46c0(void*, u32, int, int, int, int); }
extern "C" {
extern "C" void fn_004c6794(S* s, void* o) { s->c = 0; for (int i = 0; i < s->n; i++) { if (!s->e[i].on) continue; fn_00bc46a0(o, s->c + 4, 1); fn_00bc46b0(o, s->c + 4, s->m[i]->k); fn_00bc46c0(o, s->c + 4, 0, 2, 2, 1); s->c++; } }
}
