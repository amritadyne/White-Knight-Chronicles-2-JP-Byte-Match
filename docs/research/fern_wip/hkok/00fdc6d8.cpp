extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
struct O; struct Co { int z; s8 ty; s8 off; O* o() { return (O*)((char*)this + off); } };
struct P { Co* a; Co* b; };
struct HB { u8 b; HB(const HB& o) : b(o.b) {} HB(bool x) : b(x) {} };
struct Fl { virtual void v0(); virtual void v1(); virtual HB ok(O*, O*); };
struct X { virtual void v0(); virtual void v1(); virtual void go(P*); };
struct T { X* t[8][8]; };
extern "C" void fn_00fdc6d8(T* t, P* p, int n, Fl* f) { for (int i = 0; i < n; i++, p++) { if (f->ok(p->a->o(), p->b->o()).b) t->t[p->a->ty][p->b->ty]->go(p); } }
// as .fn_00fdc6d8 00fdc6d8
