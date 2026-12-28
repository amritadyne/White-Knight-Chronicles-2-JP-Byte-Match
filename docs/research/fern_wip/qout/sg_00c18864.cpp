// Array of counted references (pointer to an object with a count at 4).
#include "wkc2.h"
inline void* operator new(__SIZE_TYPE__, void* p) throw() { return p; }
inline int vinc(volatile int* p) { return ++*p; }
inline int vdec(volatile int* p) { return --*p; }
struct Obj { virtual void first(); virtual void destroy(); int n; void inc() { vinc(&n); } void dec() { if (vdec(&n) == 0) destroy(); } };
struct Ref { Obj* p; Ref(const Ref& o) : p(o.p) { if (p) p->inc(); } ~Ref() { if (p) p->dec(); p = 0; } void clear() { if (p) p->dec(); p = 0; } };
struct Arr;
extern "C" void fn_00c187a4(Arr*, u32);
struct Arr { u32 cap, n; Ref* d; Ref& at(u32 i) { return d[i]; } void grow(u32 k) { fn_00c187a4(this, k); } void add(const Ref& r) { if (n < cap) { new (d + n) Ref(r); n++; } } void push(const Ref& r) { if (cap > n) { new (&at(n)) Ref(r); n++; return; } grow(n + 4); if (cap > n) { new (&at(n)) Ref(r); n++; } } };
extern "C" void fn_00c18864(Arr* t, const Ref& r) { t->push(r); }
