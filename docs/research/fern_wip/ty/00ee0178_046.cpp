// flags: -O3 -fno-strict-aliasing -fno-exceptions
#include "wkc2.h"
struct Sh { char z[232]; u8 t; int ty() const { return t; } bool q5() const { return t == 5; } bool q4() const { return t == 4; } }; struct Ob { char z[48]; Sh** m_48; Sh* const& g(int i) const { return *(Sh**)((u32)m_48 + i * 4); } }; struct E { Ob* a; Sh* b; float f; const Sh* sa() const { return a->g(1); } const Sh* sb() const { return b; } }; struct Ar { E* d; int n; int c; E& at(int i) { return d[i]; } };
static inline bool is(const Sh* s) { return s->q5() || s->q4(); } static inline void sw(E& a, E& b) { E t = a; a = b; b = t; }
extern "C" void fn_00ee0178(Ar& v, int& m, int k) { int i = v.n - k; if (i < v.n) do { E& e = v.d[i]; if (is(e.a->g(1)) || is(e.b)) { int q = m++; sw(v.d[q], v.d[i]); } } while (++i < v.n); }
