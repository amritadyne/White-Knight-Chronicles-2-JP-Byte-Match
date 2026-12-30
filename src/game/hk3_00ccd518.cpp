#include "wkc2.h"
struct Os { void pf(const char* f, ...) __asm__("fn_00ca2ce4"); };
struct Ar { struct No** d; int n; int z; int sz() const { return n; } No* const& operator[](int i) const { return d[i]; } No*& operator[](int i) { return d[i]; } };
struct No { float f[8]; u16 c[8]; Ar h; u32 y[4]; const char* nm; };
static inline int mx(int a, int b) { return a < b ? b : a; }
inline __attribute__((used)) void xg(Os& s, const No& o, int k, float g) __asm__("xg");
inline __attribute__((used)) void xg(Os& s, const No& o, int k, float g) { if (k != 0) { for (int i = 1; i < k; i++) { s.pf("\t"); } int m = 0; int t = 0; for (int i = 0; i < 8; i++) { if (o.c[i] == 0) continue; t++; if (o.c[i] > m) { m = o.c[i]; } } if (m > 1) { if (g == 1.0f) { s.pf("%-12s(%i) ", o.nm, m); } else { s.pf("%-12s(%4.1f) ", o.nm, g * m); } } else { s.pf("%-12s    ", o.nm); } if (t > 0) { int q = t; for (int i = 0; i < 8; i++) { if (o.c[i]) { q--; float v = g * o.f[i]; if (m > o.c[i]) { v *= float(m) / o.c[i]; } if (q) { s.pf("%4.3f: ", v); } else { s.pf("%4.3f\n", v); } } } } else { s.pf("%4.3f\n", 0.0f); } } for (int i = 0; i < o.h.sz(); i++) { xg(s, *o.h[i], k + 1, g); } }
// as .xg 00ccd518
