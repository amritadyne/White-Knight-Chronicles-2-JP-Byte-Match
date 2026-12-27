#include "wkc2.h"
extern "C" {



struct ep_00956bfc_v1 { u32 b[9]; };
struct epo_00956bfc_v1 { char pad[804]; ep_00956bfc_v1 e[48]; };
extern "C" void fn_00956bfc(epo_00956bfc_v1* a0, int a1) {
    ep_00956bfc_v1* v1;
    {
        ep_00956bfc_v1* e_v1 = a0->e + 48;
        for (v1 = a0->e; v1 < e_v1; v1++) {
        if ((int)(FIELD(u32, v1, 12)) == (int)(a1)) {
            __builtin_memset((u32*)((char*)(v1)) + 0, 0, 36);
            return;
        }
        }
    }
    return;
}
}
