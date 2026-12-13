#include "wkc2.h"

extern "C" {

int fn_00a2e6f8(void*);
void* fn_00a329c8(void);
void* fn_00a32a04(void);
void fn_00bc8580(void*, void*, void*);

struct unk_00a2b7f0_gm2950;
struct unk_00a2b7f0_gm2950 {
    u32 f_0;
};
extern unk_00a2b7f0_gm2950 g_00a2b7f0_0;
void* fn_00a2b7f0(void* a0, void* a1) {
    void* t0;
    int t1;
    void* t3;
    int t4;
    int v0;
    int v1;
    t0 = fn_00a32a04();
    t1 = fn_00a2e6f8((void*)(t0));
    if ((int)(t1) == (int)(0)) {
        if ((int)(a1) <= (int)(32)) {
            fn_00bc8580((void*)((&g_00a2b7f0_0)->f_0 + 132), (void*)(a0), (void*)(a1));
            t3 = fn_00a329c8();
            t4 = fn_00a2e6f8((void*)(t3));
            v0 = (int)(t4);
        } else {
            v0 = (int)(3);
        }
        v1 = (int)(v0);
    } else {
        v1 = (int)(t1);
    }
    return (void*)(v1);
}

}
