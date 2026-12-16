#include "wkc2.h"

extern "C" {

int fn_00041b4c(int);

struct unk_00428314_gmc40;
struct unk_00428314_gmc40_0;
struct unk_00428314_gmc40 {
    unk_00428314_gmc40_0* f_0;
};
struct unk_00428314_gmc40_0 {
    char pad_0[2916];
    u32 f_b64;
    char pad_b68[2];
    u16 f_b6a;
};
extern unk_00428314_gmc40 g_00428314_0;
int fn_00428314(int a0) {
    int t0;
    t0 = fn_00041b4c((int)(a0));
    FIELD(u32, (int)((int)((u32)((&g_00428314_0)->f_0->f_b6a) << 2) + (int)((u32)((&g_00428314_0)->f_0->f_b6a) << 4)) + (int)((&g_00428314_0)->f_0->f_b64), 0) = (u32)(t0);
    return (int)(1);
}

}
