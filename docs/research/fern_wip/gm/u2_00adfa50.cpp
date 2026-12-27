#include "wkc2.h"
struct Tm { int a[8]; int b; }; extern "C" { const Tm* fn_00bcdcc0(const s64*); }
static inline bool cv(s64 t, Tm* o) { if (t < 0 || t / 1000000000 == 0) return false; return true; }
int f(s64 t, Tm* o) { if (__builtin_expect(t < 0, 0) || __builtin_expect(t == 0, 0)) { o->a[0] = 0; o->a[1] = 0; o->a[2] = 0; o->a[3] = 0; o->a[4] = 0; o->a[5] = 0; o->a[6] = 0; o->a[7] = 0; o->b = 0; return 0; } s64 s = (u64)t / 1000000000; const Tm* m = fn_00bcdcc0(&s); bool ok = m != 0; if (__builtin_expect(ok, 1)) { *o = *m; } else { o->a[0] = 0; o->a[1] = 0; o->a[2] = 0; o->a[3] = 0; o->a[4] = 0; o->a[5] = 0; o->a[6] = 0; o->a[7] = 0; o->b = 0; } return ok; }
// as ._Z1fxP2Tm 00adfa50
