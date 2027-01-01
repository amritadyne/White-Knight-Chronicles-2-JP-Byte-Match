// Copies a buffer into a new counted block and returns the reference.
#include "wkc2_gtree.h"
extern "C" { RefBlock<1>* fn_00be218c(void* x, u32 n); void fn_00bc4b40(void* d, const void* s, u32 n); void fn_010566f4(void* d, u32 n, u32 a, const char* f, int l); }
struct R : Ref<1> { R(RefBlock<1>* q) { p = q; if (q) q->addref(); }
    static RefBlock<1>* u_(const R* t) { union { u32 u; const R* r; } x; x.r = t; return ((const R*)x.u)->p; }
    RefBlock<1>* v_() const { union { u32 u; RefBlock<1>* r; } x; x.u = *(const u32*)&p; return x.r; }
    static u32 ad(const RefItem& t) { return *(u32*)t.a.p + t.k; } static u32 adp(u32 q) { return ad(*(RefItem*)q); }
    RefItem& it(int i) const { return p->e[i]; }
    u32 at(int i) const { RefItem& t = p->e[i]; return *(u32*)t.a.p + t.k; }
};
extern "C" R fn_00be21dc(void* x, const void* s, u32 n) { R r(fn_00be218c(x, n)); void* d = (void*)r.at(0); fn_00bc4b40(d, s, (n + 15) & ~15); fn_010566f4(d, n, 16, "amt", 128); return r; }
