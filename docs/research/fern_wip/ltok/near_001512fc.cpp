// flags -O2
#include "wkc2.h"

extern "C" {

int fn_0002b6e0(int);
bool fn_0105a0e8(u32, void*);
int fn_0105a1a8(u32, void*);

struct unk_001512fc_a0 {
    char pad_0[4];
    u32 f_4;
    char pad_8[180];
    u8 f_bc;
    char pad_bd[47];
    u32 f_ec;
    char pad_f0[8];
    u32 f_f8;
};
int fn_001512fc(unk_001512fc_a0* a0) {
    int t0;
    int t1;
    int t2;
    if ((int)(a0->f_f8) != (int)(1)) {
        if ((int)(a0->f_f8) != (int)(2)) {
            return (int)(0);
        }
        if ((int)(a0->f_4) != (int)(3)) {
            t0 = fn_0105a1a8((u32)(a0->f_ec), (void*)((&a0->f_bc)));
            a0->f_f8 = (u32)(13);
            return (int)(t0);
        }
        t1 = fn_0105a0e8((u32)(a0->f_ec), (void*)((&a0->f_bc)));
        return (int)(t1);
    }
    t2 = fn_0002b6e0((int)(0));
    a0->f_f8 = (u32)(13);
    return (int)(t2);
}

}
