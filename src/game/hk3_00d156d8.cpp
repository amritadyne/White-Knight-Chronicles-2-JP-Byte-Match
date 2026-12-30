// Collects the leaves of a tree of nodes, children first.
#include "wkc2.h"
extern "C" void fn_00c86620(void* a, int size);
struct Lf;
struct Arr { Lf** d; int n; int c; void pushBack(Lf* const& x) { if (n == (c & 0x3fffffff)) fn_00c86620(this, 4); d[n++] = x; } };
struct Nd { virtual ~Nd(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void a4(); virtual void a5(); virtual void a6(); virtual void a7(); virtual Lf* lf(int a, int b, Lf* p); virtual void a9(); virtual void aa(); virtual void ab(); virtual void ac(); virtual Nd* ch(int a, Nd* p); };
__attribute__((used)) inline void wt(Nd* n, Arr& o) __asm__("xg");
__attribute__((used)) inline void wt(Nd* n, Arr& o) { for (Nd* c = n->ch(0, 0); c; c = n->ch(0, c)) wt(c, o); for (Lf* c = n->lf(0, 0, 0); c; c = n->lf(0, 0, c)) o.pushBack(c);  }
// as .xg 00d156d8
