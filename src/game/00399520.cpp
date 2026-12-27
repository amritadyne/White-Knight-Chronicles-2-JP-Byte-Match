#include "wkc2.h"
extern "C" {
struct aa_00399520_0 { char p0[96]; struct { char p1[12]; u16 x[1]; } s; };
extern "C" void fn_00399520(void* a0, int a1, int a2, int a3) {
    u8 c0_ = (u8)(a1 + -1);
    u16 c1_ = (u16)(a2);
    if (!((int)(u8)(a3) != (int)(3))) {
        for (int n5 = 0; n5 < 3; n5++) {
            (((aa_00399520_0*)(a0))->s.x[c0_ + (int)(n5)]) = c1_;
        }
        return;
    } else {
        (((aa_00399520_0*)(a0))->s.x[c0_ + (u8)(a3)]) = c1_;
        return;
    }
}
}
