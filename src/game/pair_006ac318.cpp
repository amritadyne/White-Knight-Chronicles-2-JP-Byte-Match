#include "wkc2.h"
struct B { char p[584]; }; struct Q { char p[37152]; B b; }; struct S { char p[664]; Q* q; }; struct C : B { C(const B& o) : B(o) {} };
extern "C" {
extern "C" static inline void set(Q* q, B b) { q->b = b; } void fn_006ac318(S* s, B b) { set(s->q, b); }
}
