// flags -O2
#include "wkc2.h"

extern "C" {

bool fn_00bc5fb0(void*, u16);

struct unk_005a6288_g1940;
struct unk_005a6288_g1940_0;
struct unk_005a6288_g1940 {
    unk_005a6288_g1940_0* f_0;
};
struct unk_005a6288_g1940_0 {
    char pad_0[216];
    u32 f_d8;
};
extern unk_005a6288_g1940 g_005a6288_0;
void* fn_005a6288(int a0, int a1) {
    int t0;
    int v0;
    if ((int)((&g_005a6288_0)->f_0->f_d8) != (int)(0)) {
        t0 = fn_00bc5fb0((void*)((&g_005a6288_0)->f_0->f_d8), (u16)((u16)a0));
        if ((int)(t0) != (int)(0)) {
            if ((u32)(a1) <= (u32)(4)) {
                v0 = (int)(FIELD(u32, (int)((u32)(a1) << 2) + (int)(t0), 0));
            } else {
                v0 = (int)(0);
            }
            return (void*)(v0);
        }
    }
    return (void*)(0);
}

}
