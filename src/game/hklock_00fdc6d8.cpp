extern "C" void stub_any();
#include "wkc2.h"
template <class T_00fdc6d8> struct Ar_00fdc6d8 { T_00fdc6d8* d; int n; int cap; T_00fdc6d8& operator[](int i) { return d[i]; } };
struct O_00fdc6d8; struct Co_00fdc6d8 { int z; s8 ty; s8 off; O_00fdc6d8* o() { return (O_00fdc6d8*)((char*)this + off); } };
struct P_00fdc6d8 { Co_00fdc6d8* a; Co_00fdc6d8* b; };
struct HB_00fdc6d8 { u8 b; HB_00fdc6d8(const HB_00fdc6d8& o) : b(o.b) {} HB_00fdc6d8(bool x) : b(x) {} };
struct Fl_00fdc6d8 { virtual void v0(); virtual void v1(); virtual HB_00fdc6d8 ok(O_00fdc6d8*, O_00fdc6d8*); };
struct X_00fdc6d8 { virtual void v0(); virtual void v1(); virtual void go(P_00fdc6d8*); };
struct T_00fdc6d8 { X_00fdc6d8* t[8][8]; };
extern "C" void fn_00fdc6d8(T_00fdc6d8* t, P_00fdc6d8* p, int n, Fl_00fdc6d8* f) { for (int i = 0; i < n; i++, p++) { if (f->ok(p->a->o(), p->b->o()).b) t->t[p->a->ty][p->b->ty]->go(p); } }
// as .fn_00fdc6d8 00fdc6d8
