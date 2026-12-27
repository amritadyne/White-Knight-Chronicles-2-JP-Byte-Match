// flags -O2
#include "wkc2.h"

extern "C" {

int fn_00a4163c(int, void*);
int fn_00a4176c(int, void*);
bool fn_00a4189c(int, void*);

struct unk_00a5dabc_a1 {
    char pad_0[4];
    u8 f_4;
    char pad_5[3];
    u8 f_8;
    char pad_9[3];
    u8 f_c;
};
int fn_00a5dabc(int a0, unk_00a5dabc_a1* a1) {
    int t0;
    int t1;
    int t2;
    int t3;
    t0 = fn_00a4163c((int)(a0), (void*)(a1));
    if ((int)(t0) == (int)(0)) {
        return (int)(-21);
    }
    t1 = fn_00a4176c((int)(a0), (void*)((&a1->f_4)));
    if ((int)(t1) == (int)(0)) {
        return (int)(-21);
    }
    t2 = fn_00a4163c((int)(a0), (void*)((&a1->f_8)));
    if ((int)(t2) == (int)(0)) {
        return (int)(-21);
    }
    t3 = fn_00a4189c((int)(a0), (void*)((&a1->f_c)));
    if ((int)(t3) != (int)(0)) {
        return (int)(0);
    }
    return (int)(-21);
}

}
