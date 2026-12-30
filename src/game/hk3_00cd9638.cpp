// The world transform of a node: its parents' transforms times its own.
#include "wkc2.h"
#include <altivec.h>
struct Tf { vector float c[4]; void mul(const Tf& a, const Tf& b) __asm__("fn_00c89860"); };
struct Nd { virtual ~Nd(); virtual void f1(); virtual void f2(); virtual void gt(Tf& t) const; virtual void f4(); virtual void f5(); virtual void f6(); virtual void f7(); virtual Nd* pa() const; };
__attribute__((used)) inline void wt(const Nd* n, Tf& t) __asm__("xg");
__attribute__((used)) inline void wt(const Nd* n, Tf& t) { if (n->pa()) { Tf a; wt(n->pa(), a); Tf b; n->gt(b); t.mul(a, b); } else { n->gt(t); } }
// as .xg 00cd9638
