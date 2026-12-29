#include "wkc2.h"
struct N { N* nx; char v[16]; u32 w; }; struct S { char p[60]; N* h; char q[32]; u64 on : 1; u64 y : 63; }; extern "C" { struct Gz { u32 p[5]; void* k20; }; extern Gz* g_014fae3c; void fn_0098716c(void*, void*, u8); }
extern "C" {
void fn_009aca4c(S* s, u8 k, u8 f) { void* o = g_014fae3c->k20; for (N* n = s->h; n; n = n->nx) { if (n->w & 262144) continue; fn_0098716c(o, n->v, k); n->w |= 262144; n->w &= ~1048576; if (f) n->w |= 2; } s->on = 1; }
}
