#include "wkc2.h"

struct Cn { int a, n; }; struct RO { virtual void v0(); virtual void w1(); Cn* c; }; struct P { int* b; u32 o; P() { b = 0; o = 0; } ~P() { if (b) { RO* r = (RO*)(*b + o); if (--r->c->n == 0) r->w1(); b = 0; o = 0; } } }; struct Q { u32 a, b; Q() { a = 0; b = 0; } }; struct M { char p[160]; M() __asm__("fn_009524f0"); }; struct D_009504ac { P a, b; M m; bool f1 : 1; bool f2 : 1; u64 z8 : 6; Q x, y1, z; D_009504ac(); }; D_009504ac::D_009504ac() : f1(0), f2(0) {}
