#include "wkc2.h"
#include "wkc2.h"
extern "C" void stub_any();
struct Bl; extern "C" { void fn_00b2decc(Bl*); void fn_00b2df78(Bl*); }
struct Rf { Bl* p; void rel() { if (p) { fn_00b2decc(p); p = 0; } } Rf() { p = 0; } Rf(const Rf& o) { p = o.p; if (p) fn_00b2df78(p); } ~Rf() { rel(); } Rf& operator=(const Rf& o) { if (this != &o) { rel(); p = o.p; if (p) fn_00b2df78(p); } return *this; } };
struct Q { char z[24]; s16 h; }; struct E { u32 a; Q* q; int z; u32 b; }; struct T { Rf r; E e[64]; };
extern "C" void __attribute__((noinline)) stub_00969ea8(Q* q, Rf* r) { __asm__ volatile ("" : : "r"(q), "r"(r)); stub_any(); }
extern "C" int fn_0096a300(T* t) { E* e = t->e; for (int i = 0; i < 64; i++, e++) { Q* q = e->q; e->z = 0; if (q) { q->h = 0; Rf r(t->r); stub_00969ea8(q, &r); } } return 0; }
