// flags: -O3 -fno-strict-aliasing -fno-exceptions
#include "wkc2.h"
struct Sh { char z[232]; u8 t; int ty() const { return t; } bool q5() const { return t == 5; } bool q4() const { return t == 4; } }; struct Ob { char z[48]; Sh** m_48; Sh* const& g(int i) const { return m_48[i]; } }; struct E { Ob* a; Sh* b; float f; }; struct Ar { E* d; int n; int c; };
static inline bool is(const Sh* s) { return s->ty() == 5 || s->ty() == 4; } static inline void sw(E& a, E& b) { E t = a; a = b; b = t; }
extern "C" void fn_00ee0178(Ar& v, int& m, int k) { int n = v.n; for (int i = n - k; i < v.n; i++) { E& e = v.d[i]; if (e.a->g(1)->q5() || e.a->g(1)->q4() || e.b->q5() || e.b->q4()) { int q = m++; sw(v.d[q], v.d[i]); }  } }
