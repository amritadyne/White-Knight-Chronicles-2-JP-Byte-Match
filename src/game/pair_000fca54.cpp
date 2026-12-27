#include "wkc2.h"

extern "C" {

void fn_010590c8(int);

struct unk_000fca54_a2 {
    bool pad_0[861152];
    u32 f_d23e0;
    signed char pad_d23e4[4];
    u32 f_d23e8;
    char pad_d23ec[52];
    u64 f_d2420;
};
void fn_000fca54(long long a0, u64 a1, unk_000fca54_a2* a2) {
    if (1283 != a0) {
        if (1286 != a0) {
            if (1285 != a0) {
                if (1287 != a0) {
                    if (1284 != a0) {
                        return;
                    } __typeof__(a2->f_d2420) x_0 = a2->f_d2420;
                    a2->f_d23e0 = (s8)(0);
                    a2->f_d2420 = (u64)((unsigned long long)(x_0) & 0xffffffff3fffffffULL);
                    return;}
                if ((a1) == (0)) {
                    return;
                }
                fn_010590c8((u32)(255));
                return;
            }
            if (((u32)(a2->f_d23e8) & 0x1) == ((u32)(0))) {
                return;
            }
            a2->f_d23e0 = (int)(3);
            return;
        }
        a2->f_d23e0 = (u32)(2);
        return;
    }
    a2->f_d23e0 = (4);
}

}
