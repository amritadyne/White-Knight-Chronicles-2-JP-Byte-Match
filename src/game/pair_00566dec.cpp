#include "wkc2.h"
struct It { u32 a, b; }; struct Lk { It a; It b; }; struct S { char p[127704]; char m[1]; }; struct R { char p[60]; u32 k; }; extern "C" { void fn_005c6190(Lk*); bool fn_005c6bdc(void*, Lk*, int, int); void fn_005c6e70(It*, void*, u64); bool fn_005c61ec(It*); R* fn_005c6aac(void*, It*); } extern "C" static u32 __attribute__((noinline)) stub_0055e574(S* p0) { u32 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

extern "C" {
extern "C" void fn_00566dec(S* s, u64 k) { void* m = s->m; Lk l; fn_005c6190(&l); if (fn_005c6bdc(m, &l, 0, 0)) return; fn_005c6e70(&l.b, m, k); if (!fn_005c61ec(&l.b)) return; R* r = fn_005c6aac(m, &l.b); if (!r) return; r->k = stub_0055e574(s); }
}
