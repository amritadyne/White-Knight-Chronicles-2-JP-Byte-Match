#include "wkc2.h"
struct Mm { const char* p; const struct No* gt() const __asm__("fn_010576e4"); };
struct No { int n() const __asm__("fn_010576b4"); const Mm& m(int i) const __asm__("fn_010576c4"); const No* pa() const __asm__("fn_010576a4"); };
struct Ma { int g(const void* k, u32 d) __asm__("fn_01057674"); void s(const void* k, u32 v) __asm__("fn_01057684"); };
typedef void (*Cb)(const Mm& m);
inline __attribute__((used)) void xg(const No& c, Ma& m, int f, Cb cb) __asm__("xg");
inline __attribute__((used)) void xg(const No& c, Ma& m, int f, Cb cb) { const int o = m.g(&c, 0); if ((o & f) == 0) { m.s(&c, o | f); for (int i = 0; i < c.n(); i++) { const Mm& x = c.m(i); const No* y = x.gt(); if (y) xg(*y, m, f, cb); cb(x); } if (c.pa()) xg(*c.pa(), m, f, cb); } }
// as .xg 00fd2448
