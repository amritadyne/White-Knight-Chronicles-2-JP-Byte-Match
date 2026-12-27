#include "wkc2.h"
typedef unsigned long long u64;
extern "C" void *memset(void*, int, unsigned long);
struct Ad_00a2d414 { u32 t; u8 d[16]; u32 v; }; struct B8_00a2d414 { u8 b[8]; }; struct B16_00a2d414 { u8 b[16]; };
extern "C" { void fn_00a3cfac(void*, const void*); void fn_00a3cf08(void*, u64); void fn_00a3cec0(void*, u64); }
u32 f_00a2d414(const Ad_00a2d414* a, u32* o_t, u8* o, u32 n, u16* p, u16* q) { if (!a || !o_t || !o || !p || !q || n < 16) return 3; u32 t = a->t; *p = a->v; *o_t = t; *q = 0; /*T*/ switch (t) { case 1: case 2: case 3: __builtin_memcpy(o, a->d, 16); break; case 4: case 5:  { u64 v; __builtin_memcpy(&v, a->d, 8); fn_00a3cec0(o, v); } break; case 6: case 7: { u64 v; __builtin_memcpy(&v, a->d, 8); fn_00a3cec0(o, v); *q = a->v >> 16; } break; default: return 3; } return 0; }
// as ._Z10f_00a2d414PK11Ad_00a2d414PjPhjPtS4_ 00a2d414
