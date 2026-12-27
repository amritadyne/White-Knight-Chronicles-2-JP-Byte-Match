// flags -O2
#include "wkc2.h"

extern "C" {

bool fn_001af6c0(void*);

struct unk_00177c68_a0 {
    char pad_0[52];
    u32 f_34;
    char pad_38[952];
    u64 f_3f0;
    char pad_3f8[328];
    u32 f_540;
    char pad_544[4];
    u64 f_548;
};
int fn_00177c68(unk_00177c68_a0* a0) {
    int t0;
    int v0;
    int v1;
    int v2;
    int v3;
    int v4;
    int v5;
    if ((int)((u32)(a0->f_540) & 0x1) != (int)(0)) {
        if ((long long)((u32)(a0->f_3f0 >> 63)) != 0) {
            if ((long long)((u32)(a0->f_548 >> 63)) == 0) {
                if ((long long)((u32)(a0->f_3f0 >> 63)) != 0) {
                    if ((int)((int)((a0->f_3f0 >> 61) & 0x1)) == (int)(0)) {
                        if ((int)(a0->f_34) != (int)(0)) {
                            t0 = fn_001af6c0((void*)(a0->f_34));
                            v0 = (int)(t0);
                        } else {
                            v0 = (int)(a0->f_34);
                        }
                        v1 = (int)(v0);
                    } else {
                        v1 = (int)(a0);
                    }
                    v2 = (int)(v1);
                } else {
                    v2 = (int)(a0);
                }
                v3 = (int)(v2);
            } else {
                v3 = (int)(a0);
            }
            v4 = (int)(v3);
        } else {
            v4 = (int)(a0);
        }
        v5 = (int)(v4);
    } else {
        v5 = (int)(a0);
    }
    return (int)(v5);
}

}
