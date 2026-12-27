// flags -O2
#include "wkc2.h"

extern "C" {

int fn_00993bec(u32, int);
int fn_00993e3c(void*);
void fn_00bc8a50(void*);

struct unk_009947cc_a0 {
    char pad_0[12];
    u32 f_c;
};
int fn_009947cc(unk_009947cc_a0* a0, int a1) {
    void* t0;
    t0 = (void*)fn_00993bec((u32)(a0->f_c), (int)(a1));
    if ((int)(t0) != (int)(0)) {
        FIELD(u32, t0, 20) = (u32)(FIELD(u32, t0, 20) + -1);
        if ((int)(FIELD(u32, t0, 20)) > (int)(0)) {
            return (int)(1);
        }
        if ((int)(FIELD(u32, t0, 8)) != (int)(-1)) {
            fn_00bc8a50((void*)(FIELD(u32, t0, 8)));
            fn_00993e3c((void*)(t0));
            return (int)(1);
        } else {
            fn_00993e3c((void*)(t0));
            return (int)(1);
        }
    }
    return (int)(0);
}

}
