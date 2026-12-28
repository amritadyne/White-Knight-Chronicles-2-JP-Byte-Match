// flags: -O3 -fno-strict-aliasing -fno-exceptions
#include "wkc2.h"
struct Sh { char z[232]; u8 t; }; struct Ob { char z[48]; Sh** m_48; }; struct E { Ob* a; Sh* b; float f; }; struct Ar { E* d; int n; int c; };
static inline bool is(const Sh* s) { return s->t == 5 || s->t == 4; } static inline bool is2(E* e) { return is(e->a->m_48[1]) || is(e->b); } static inline void sw(E& a, E& b) { E t = a; a = b; b = t; }
extern "C" void fn_00ee0178(Ar& v, int& m, int k) { int n = v.n; for (int i = n - k; i < v.n; i++) { E& e = v.d[i]; const Sh* s = *(const Sh**)((u32)(e.a->m_48 + 1)); u8 q = s->t; if (q == 5 || q == 4 || e.b->t == 5 || e.b->t == 4) { sw(v.d[m], v.d[i]); m++; } } }
