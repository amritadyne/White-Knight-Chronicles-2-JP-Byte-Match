#include "wkc2_ref.h"

template <int N> struct RefI_00c1b6f4 {
    RefBlock<N>* p;
    void free() { if (p) { ref_dec(&p->n); if (ref_get(&p->n) == 0) delete p; p = 0; } }
    RefI_00c1b6f4() { p = 0; }
    ~RefI_00c1b6f4() { free(); }
};
struct Bs_00c1b6f4 { virtual ~Bs_00c1b6f4() {} };
struct M_00c1b6f4 : Bs_00c1b6f4 { };
struct D_00c1b6f4 : M_00c1b6f4 { int a; RefI_00c1b6f4<2> r[4]; virtual ~D_00c1b6f4(); };
D_00c1b6f4::~D_00c1b6f4() {}
// as ._ZN10D_00c1b6f4D1Ev 00c1b6f4
