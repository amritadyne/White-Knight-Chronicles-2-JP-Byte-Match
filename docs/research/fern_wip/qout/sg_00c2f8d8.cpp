// Destroys and frees a vector of 28-byte records (three words and a string).
#include "wkc2.h"
extern "C" void fn_00c2ee04(void*);
void operator delete(void* p) throw() __asm__("fn_01056574");
struct Sx { char z[16]; ~Sx() { fn_00c2ee04(this); } };
struct E { u32 k[3]; Sx s; };
struct It { union { u32 u; E* p; }; It(E* q) { p = q; } };
inline E*& P(E*& p) { return p; }
inline E*& P(It& p) { return p.p; }
struct V { u32 al; E *f, *l, *m; static void d1(E* q) { q->~E(); } static void d2(E* p, E* e) { for (; p != e; ++p) p->~E(); } static void d(E* p, It e) { E* i = P(p); E* z = P(e); for (; i != z; ++i) i->~E(); } void tidy() { if (f != 0) { d(f, l); ::operator delete(f); } f = 0; l = 0; m = 0; } };
extern "C" void fn_00c2f8d8(V* v) { v->tidy(); }
