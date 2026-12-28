#include "wkc2.h"

// A record whose vectors are destroyed in reverse order; the inner vectors'
// destructors are out of line.
extern "C" void fn_01056574(u32) throw();
extern "C" void fn_00c2eef4(u32 s, bool built, u32 n) throw();

template <class T> struct gvec {
    u32 al; T* f; T* l; T* e;
    static void destroy1(void* q) { ((T*)q)->~T(); }
    static void destroy(T* a, T* b) { for (; a != b; ++a) destroy1(a); }
    ~gvec() {
        if (f != 0) { destroy(f, l); fn_01056574((u32)f); }
        f = 0; l = 0; e = 0;
    }
};
typedef void (*dtor_fn)(u32);
extern "C" { void fn_00c2edb4(u32) throw(); void fn_00c2f8d8(u32) throw(); void fn_00c2ee54(u32) throw(); void fn_00c2eea4(u32) throw(); }
template <dtor_fn F> struct xvec { u32 al, f, l, e; ~xvec() { F((u32)this); } };
template <int N, dtor_fn F> struct rec { u32 pad[N]; xvec<F> v; };
struct gstr { u32 w[7]; ~gstr() { fn_00c2eef4((u32)this, true, 0); } };
struct D_00c2f968 {
    u32 pad0[5];
    gvec<gstr> v20;
    u32 pad36[25];
    gvec<u32> v136;
    u32 pad152[3];
    gvec<u32> v164;
    u32 pad180;
    gvec<rec<1, fn_00c2eea4> > v184;
    u32 pad200[2];
    gvec<rec<5, fn_00c2ee54> > v208;
    u32 pad224;
    gvec<rec<3, fn_00c2f8d8> > v228;
    gvec<rec<3, fn_00c2edb4> > v244;
};
extern "C" void fn_00c2f968(D_00c2f968* p) { p->~D_00c2f968(); }
