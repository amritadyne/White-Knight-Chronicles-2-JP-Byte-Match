#include "wkc2.h"

extern "C" {

int fn_0012785c(void*);

struct unk_00104660_gm69ac;
struct unk_00104660_gm69ac_0;
struct unk_00104660_gm69ac {
    unk_00104660_gm69ac_0* f_0;
};
struct unk_00104660_gm69ac_0 {
    char pad_0[132];
    void* f_84;
};
extern unk_00104660_gm69ac g_00104660_0;
u8 fn_00104660(bool a0) {
    int t0;
    if ((int)(FIELD(u32, (int)(a0) + 851968, 4044)) != (int)(0)) {
        if (((&g_00104660_0)->f_0->f_84) != 0) {
            t0 = fn_0012785c((void*)((&g_00104660_0)->f_0->f_84));
            if ((int)(t0) != (int)(0)) {
                if (!((int)(t0) != (int)(1))) {
                    return (u8)(0);
                } else {
                    return (u8)(-1);
                }
            }
            return (u8)(1);
        }
    }
    return (u8)(0);
}

}
