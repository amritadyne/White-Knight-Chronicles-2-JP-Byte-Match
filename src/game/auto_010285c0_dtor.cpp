// By hand: destructors of an object that frees a buffer when it owns one
// (D2 fn_010290b4, D0 fn_01029170). The root class's virtual destructor
// behind an empty base gives the second vtable store on both paths.
#include "wkc2.h"

extern "C" {
void fn_00ba0fcc(u32) throw();
void fn_00bada68(void*);
}

struct stub_010290b4_root {
    static void operator delete(void* p) { fn_00bada68(p); }
    virtual ~stub_010290b4_root() {}
};
struct stub_010290b4_base : stub_010290b4_root { };
struct dt_010290b4 : stub_010290b4_base {
    u32 f_4;
    u32 f_8;
    u32 f_c;
    u32 f_10;
    u32 f_14;
    virtual ~dt_010290b4();
};
dt_010290b4::~dt_010290b4() {
    if (f_14)
        fn_00ba0fcc(f_8);
}
