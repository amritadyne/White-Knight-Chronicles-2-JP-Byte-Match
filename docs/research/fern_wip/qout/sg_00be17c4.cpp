// Sets the second entry of a two-entry reference block.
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
struct RefItem { int k; Arr a; RefItem() : k(0) {} RefItem(int k_, const Arr& a_) : k(k_), a(a_) {} ~RefItem() {} };
static inline RefItem make_item(int k, const Arr& a) { return RefItem(k, a); }
struct B2 { int n; RefItem e[2]; };
extern "C" void fn_00be17c4(B2* b, const Arr* s, int k) { b->e[1] = RefItem(k, *s); }
