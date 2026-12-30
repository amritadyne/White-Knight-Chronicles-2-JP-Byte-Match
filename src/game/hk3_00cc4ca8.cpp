#include "wkc2.h"
template<class T> struct Ar { T* d; int n; int c; T& operator[](int i) { return d[i]; } const T& operator[](int i) const { return d[i]; } int sz() const { return n; } };
struct Nd { float v[8]; u16 c[8]; Ar<Nd*> ch; float f64, f68; Nd* pa; const char* nm; int rf; int ix; };
void xg(Nd* n, int i, float s) __asm__("xg");
void xg(Nd* n, int i, float s) { n->v[i] *= s; n->c[i] = 0; for (int j = 0; j < n->ch.sz(); j++) { xg(n->ch[j], i, s); } }
// as .xg 00cc4ca8
