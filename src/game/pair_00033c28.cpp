#include "wkc2.h"
#include "wkc2.h"
struct S { u32 a; u32 p; int z; u32 cap; u32 pos; u32 id; u8 own; }; extern "C" { void fn_00bc2ee0(void*, void*, u32); int fn_00bc2f30(void*, int, u32); }
extern "C" int fn_00033c28(S* s, int f, char c) { if (!s->p) return 0; s->id = 0; s->pos = s->p - s->a; if (f && s->own) fn_00bc2f30((void*)s->a, c, s->cap); if (s->pos) fn_00bc2f30((void*)s->a, 0, s->pos); return 1; }
