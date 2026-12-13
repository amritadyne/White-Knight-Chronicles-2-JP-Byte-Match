#include "wkc2.h"

extern "C" {

int fn_00a15f98(void*);

struct unk_00a14188_gm2b08;
struct unk_00a14188_gm2b08 {
    char pad_0[3180];
    u32 f_c6c;
};
extern unk_00a14188_gm2b08 g_00a14188_0;
void* fn_00a14188(void* a0) {
    int t0;
    int v1;
    int v3;
    if ((int)((&g_00a14188_0)->f_c6c) == (int)(1)) {
        if ((int)(a0) != (int)(0)) {
            t0 = fn_00a15f98((void*)(a0));
            v1 = (int)(t0);
        } else {
            v1 = (int)(2);
        }
        v3 = (int)(v1);
    } else {
        v3 = (int)(5);
    }
    return (void*)(v3);
}

}
