// Array of counted references (pointer to an object with a count at 4).
#include "wkc2.h"
inline void* operator new(__SIZE_TYPE__, void* p) throw() { return p; }
inline int vinc(volatile int* p) { return ++*p; }
inline int vdec(volatile int* p) { return --*p; }
struct Obj { virtual void first(); virtual void destroy(); int n; void inc() { vinc(&n); } void dec() { if (vdec(&n) == 0) destroy(); } };
struct Ref { Obj* p; Ref(const Ref& o) { Obj* q = o.p; p = q; if (q) q->inc(); } ~Ref() { clear(); } void clear() { if (p) { p->dec(); p = 0; } } };
struct Arr;
extern "C" void fn_000f3500(int, void*, u32);
struct Arr { u32 cap, n; Ref* d; void clear(u8 k) { if (d) { for (u32 i = 0; i < n; i++) d[i].clear(); if (!k) { fn_000f3500(1, d, cap * 4); d = 0; cap = 0; } n = 0; } } };
extern "C" void fn_00c18b50(Arr* t, u8 k) { t->clear(k); }
