// flags -O2
#include "wkc2.h"

extern "C" {

void wkc2_may_throw(void);
bool fn_00035700(u32);
void fn_00035734(u32, void*, void*);
void fn_00035ad4(u32);
int fn_0063acb4(u32, void*);

struct unk_005ee1ac_l;
struct unk_005ee1ac_l {
    u32 f_0;
    u32 f_4;
    u32 f_8;
    u32 f_c;
};
struct unk_005ee1ac_a0 {
    char pad_0[4104];
    u32 f_1008;
    u32 f_100c;
    char pad_1010[160];
    u32 f_10b0;
};
struct guard_005ee1ac { guard_005ee1ac() {} ~guard_005ee1ac() {} };
int fn_005ee1ac(unk_005ee1ac_a0* a0) {
    guard_005ee1ac _g;
    int t0;
    unk_005ee1ac_l l;
    if ((int)(a0->f_1008) != (int)(1)) {
        return (int)(-1);
    }
    t0 = fn_00035700((u32)(a0->f_100c));
    if ((int)(t0) != (int)(6)) {
        return (int)(-1);
    }
    l.f_4 = (u32)(0);
    l.f_0 = (u32)(0);
    fn_00035734((u32)(a0->f_100c), (void*)((&l)), (void*)((&l.f_4)));
    l.f_c = (u32)(l.f_4);
    l.f_8 = (u32)(l.f_0);
    fn_0063acb4((u32)(a0->f_10b0), (void*)((&l.f_8)));
    fn_00035ad4((u32)(a0->f_100c));
    a0->f_1008 = (u32)(2);
    a0->f_100c = (u32)(-1);
    return (int)(0);
}

}
