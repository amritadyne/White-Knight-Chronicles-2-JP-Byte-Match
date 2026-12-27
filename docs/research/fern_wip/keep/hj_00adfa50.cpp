#include "wkc2.h"
struct Tm { int a[8]; int b; }; extern "C" { const Tm* fn_00bcdcc0(const s64*); }
static inline bool cv(s64 t, Tm* o) { if (t < 0 || t / 1000000000 == 0) return false; return true; }
int f(s64 t, Tm* o) { if (__builtin_expect(t < 0, 0) || __builtin_expect(t / 1000000000 == 0, 0)) { o->a[7] = o->a[6] = o->a[5] = o->a[4] = o->a[3] = o->a[2] = o->a[1] = o->a[0] = o->b = 0; return 0; } s64 s = (u64)t / 1000000000; const Tm* m = fn_00bcdcc0(&s); if (__builtin_expect(m == 0, 0)) { o->a[7] = o->a[6] = o->a[5] = o->a[4] = o->a[3] = o->a[2] = o->a[1] = o->a[0] = o->b = 0; return 0; } o->a[0] = m->a[0]; o->a[1] = m->a[1]; o->a[2] = m->a[2]; o->a[3] = m->a[3]; o->a[4] = m->a[4]; o->a[5] = m->a[5]; o->a[6] = m->a[6]; o->a[7] = m->a[7]; o->b = m->b; return 1; }
// as ._Z1fxP2Tm 00adfa50
