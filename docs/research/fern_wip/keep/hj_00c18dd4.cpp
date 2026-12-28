#include "wkc2.h"
void operator delete(void* p) throw() __asm__("fn_01056574");
extern "C" { void fn_00bc3750(void* p); void fn_00bc37f0(void* p); void fn_00bc3830(void* p); void fn_000f3500(void* heap, void* p, u32 size); void* fn_000f3574(void* heap, u32 size, u32 align); }
static inline void rel_(void** q) { if (*q) { fn_00bc3750(*q); *q = 0; } }
struct Arr {
    void* p;
    Arr() { fn_00bc3830(this); }
    Arr(const Arr& o) : p(o.p) { if (p) fn_00bc37f0(p); }
    ~Arr() { u32 q = (u32)this; Arr* a = (Arr*)q; if (a->p) { fn_00bc3750(a->p); a->p = 0; } }
    void clear() { if (p) { fn_00bc3750(p); p = 0; } }
    Arr& operator=(const Arr& o) { if (this != &o) { clear(); p = o.p; if (p) fn_00bc37f0(p); } return *this; }
};
struct RefItem { int k; Arr a; RefItem() : k(0) {} RefItem(int k_, const Arr& a_) : k(k_), a(a_) {} };
struct RH { int n; RH() : n(0) {} };
struct RB : RH { RefItem e[2]; RB(const RefItem& s, const RefItem& t) { init(s, t); } void init(const RefItem& s, const RefItem& t) { n = 0; at(0) = s; at(1) = t; }
    void* operator new(__SIZE_TYPE__ s) { return fn_000f3574(0, 4 + 8 * 2, 16); }
    void operator delete(void* p) { fn_000f3500(0, p, 4 + 8 * 2); }
    RefItem& at(int k) { return e[k]; } };
extern "C" RB* fn_00c18dd4(const Arr* a, const Arr* b, int ka, int kb) { return new RB(RefItem(ka, *a), RefItem(kb, *b)); }
