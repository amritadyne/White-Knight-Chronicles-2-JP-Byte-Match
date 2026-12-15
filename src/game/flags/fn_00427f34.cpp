#include "wkc2.h"

extern "C" {

int fn_00041b4c(void*);

struct unk_00427f34_gmc40;
struct unk_00427f34_gmc40_0;
struct unk_00427f34_gmc40 {
    unk_00427f34_gmc40_0* f_0;
};
struct unk_00427f34_gmc40_0 {
    char pad_0[2940];
    u32 f_b7c;
    char pad_b80[2];
    u16 f_b82;
};
extern unk_00427f34_gmc40 g_00427f34_0;
int fn_00427f34(void* a0, int a1) {
    int t0;
    if ((int)(a1) != (int)(1)) {
        return (int)(0);
    }
    t0 = fn_00041b4c((void*)(a0));
    FIELD(u32, (int)((u32)((&g_00427f34_0)->f_0->f_b82) << 4) + (int)((&g_00427f34_0)->f_0->f_b7c), 4) = (u32)(t0);
    return (int)(1);
}

}
