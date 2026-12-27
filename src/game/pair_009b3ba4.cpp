#include "wkc2.h"
struct slot_state { int state; u32 f_4; union { u64 q[4]; u32 w[8]; }; u32 z[8]; u32 a, b; bool free_() const { return state == -1; } };
extern "C" { void* memset(void*, int, __SIZE_TYPE__);
extern "C" int fn_009b3ba4(slot_state* s) { if (!s->free_()) return 0; s->state = 5; memset(s->q, 0, sizeof(s->q)); s->w[0] = 1; s->a = 0; s->b = 0; return 1; } }
