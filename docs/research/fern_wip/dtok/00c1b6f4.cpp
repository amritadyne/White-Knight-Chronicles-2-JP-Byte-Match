#include "wkc2_ref.h"

template <int N> struct RefI {
    RefBlock<N>* p;
    void free() { if (p) { ref_dec(&p->n); if (ref_get(&p->n) == 0) delete p; p = 0; } }
    RefI() { p = 0; }
    ~RefI() { free(); }
};
struct Bs { virtual ~Bs() {} };
struct M : Bs { };
struct D : M { int a; RefI<2> r[4]; virtual ~D(); };
D::~D() {}
// as ._ZN1DD1Ev 00c1b6f4
