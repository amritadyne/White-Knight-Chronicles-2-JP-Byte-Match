#include "wkc2.h"
struct P { virtual void f0(); virtual void f1(); virtual void f2(); virtual void f3(); virtual void f4(); virtual void f5(); virtual void f6(); virtual void f7(); virtual void f8(); virtual void f9(); virtual void f10(); virtual float f11(); }; struct Q { char p[60]; float v; }; struct S { P* p; Q* q; };
extern "C" int fn_009aaf94(S* s) { P* p = s->p; Q* q = s->q; if (p && q) { q->v = p->f11(); return 1; } return 0; }
