#include "wkc2.h"

extern "C" {

void* fn_00bc7ab0(void*, void*);

struct unk_005a6220_g1940;
struct unk_005a6220_g1940_0;
struct unk_005a6220_g1940 {
    unk_005a6220_g1940_0* f_0;
};
struct unk_005a6220_g1940_0 {
    char pad_0[216];
    u32 f_d8;
};
extern unk_005a6220_g1940 g_005a6220_0;
int fn_005a6220(void* a0) {
    void* t0;
    int v0;
    int v1;
    if ((int)((&g_005a6220_0)->f_0->f_d8) != (int)(0)) {
        t0 = fn_00bc7ab0((void*)((&g_005a6220_0)->f_0->f_d8), (void*)(a0));
        if ((int)(t0) != (int)(0)) {
            v0 = (int)((u32)(-__builtin_abs((int)(FIELD(u32, t0, 0)))) >> 31);
        } else {
            v0 = (int)(0);
        }
        v1 = (int)(v0);
    } else {
        v1 = (int)(0);
    }
    return (int)(v1);
}

}
