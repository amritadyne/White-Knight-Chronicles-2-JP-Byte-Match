// flags -O2
#include "wkc2.h"

extern "C" {

int fn_003f49ac(void*);
bool fn_00bc2fc0(void*, void*);

struct unk_00549fd8_g1520;
struct unk_00549fd8_g1520_0;
struct unk_00549fd8_g1520_0_6c;
struct unk_00549fd8_g1520_0_6c_8;
struct unk_00549fd8_g1520 {
    unk_00549fd8_g1520_0* f_0;
};
struct unk_00549fd8_g1520_0 {
    char pad_0[108];
    unk_00549fd8_g1520_0_6c* f_6c;
};
struct unk_00549fd8_g1520_0_6c {
    char pad_0[8];
    unk_00549fd8_g1520_0_6c_8* f_8;
};
struct unk_00549fd8_g1520_0_6c_8 {
    char pad_0[284];
    u32 f_11c;
};
struct unk_00549fd8_a1 {
    u8 f_0;
};
extern unk_00549fd8_g1520 g_00549fd8_0;
int fn_00549fd8(int a0, unk_00549fd8_a1* a1) {
    int t0;
    int t1;
    if ((int)(a1) != (int)(0)) {
        if ((int)(a1->f_0) != (int)(0)) {
            if ((int)((&g_00549fd8_0)->f_0->f_6c->f_8->f_11c) != (int)(0)) {
                if ((u32)(a0) > (u32)(15)) {
                    return (int)(0);
                }
                t0 = fn_003f49ac((void*)((&g_00549fd8_0)->f_0->f_6c->f_8->f_11c));
                if ((int)(t0) == (int)(0)) {
                    return (int)(0);
                }
                if ((int)(FIELD(u32, (int)(t0) + (int)((u32)(a0) * 120), 0)) >= (int)(0)) {
                    return (int)(1);
                }
                t1 = fn_00bc2fc0((void*)((char*)((int)(t0) + (int)((u32)(a0) * 120)) + 28), (void*)(a1));
                return (int)((t1 == 0));
            }
        }
    }
    return (int)(0);
}

}
