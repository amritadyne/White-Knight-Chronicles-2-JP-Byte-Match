// flags -O2
#include "wkc2.h"

extern "C" {

void* fn_0012785c(void*);
int fn_008161b8(u32, float);

struct unk_00106168_gm68a8;
struct unk_00106168_gm68ac;
struct unk_00106168_gm68b0;
struct unk_00106168_gm699c;
struct unk_00106168_gm69ac;
struct unk_00106168_gm699c_0;
struct unk_00106168_gm69ac_0;
struct unk_00106168_gm699c_0_0;
struct unk_00106168_gm68a8 {
    u8 f_0;
};
struct unk_00106168_gm68ac {
    u8 f_0;
};
struct unk_00106168_gm68b0 {
    u8 f_0;
};
struct unk_00106168_gm699c {
    unk_00106168_gm699c_0* f_0;
};
struct unk_00106168_gm69ac {
    unk_00106168_gm69ac_0* f_0;
};
struct unk_00106168_gm699c_0 {
    unk_00106168_gm699c_0_0* f_0;
    char pad_4[80];
    u32 f_54;
};
struct unk_00106168_gm69ac_0 {
    char pad_0[132];
    u32 f_84;
};
struct unk_00106168_gm699c_0_0 {
    char pad_0[276];
    u16 f_114;
};
extern unk_00106168_gm68b0 g_00106168_0;
extern unk_00106168_gm68ac g_00106168_1;
extern unk_00106168_gm68a8 g_00106168_2;
extern unk_00106168_gm699c g_00106168_3;
extern unk_00106168_gm69ac g_00106168_4;
void fn_00106168(void) {
    int t0;
    int t1;
    if ((int)((&g_00106168_0)->f_0) == (int)(0)) {
        if ((int)((&g_00106168_1)->f_0) != (int)(0)) {
            if ((int)((&g_00106168_2)->f_0) != (int)(0)) {
                if ((int)((&g_00106168_3)->f_0->f_0) != (int)(0)) {
                    if ((int)((&g_00106168_3)->f_0->f_0->f_114) != (int)(321)) {
                        if ((int)((&g_00106168_3)->f_0->f_0->f_114) != (int)(203)) {
                            if ((int)((&g_00106168_4)->f_0->f_84) != (int)(0)) {
                                t0 = (int)fn_0012785c((void*)((&g_00106168_4)->f_0->f_84));
                                if ((int)(t0) != (int)(0)) {
                                    t1 = fn_008161b8((u32)((&g_00106168_3)->f_0->f_54), (float)(0.10000000149011612f));
                                }
                            }
                        }
                    }
                }
            }
        }
    }
}

}
