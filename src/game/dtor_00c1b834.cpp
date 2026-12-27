#include "wkc2_ref.h"

template <int N> struct RefI_00c1b834 {
    RefBlock<N>* p;
    void free() { if (p) { ref_dec(&p->n); if (ref_get(&p->n) == 0) delete p; p = 0; } }
    RefI_00c1b834() { p = 0; }
    ~RefI_00c1b834() { free(); }
};
struct Bs_00c1b834 { virtual ~Bs_00c1b834() {} };
struct M_00c1b834 : Bs_00c1b834 { };
struct D_00c1b834 : M_00c1b834 { int a; RefI_00c1b834<2> r[4]; virtual ~D_00c1b834(); void operator delete(void* p) { fn_000f3500(0, p, 28); } };
D_00c1b834::~D_00c1b834() {}
// as ._ZN10D_00c1b834D0Ev 00c1b834
