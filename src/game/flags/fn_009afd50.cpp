#include "wkc2.h"

extern "C" {


struct unk_009afd50_gm36d0;
struct unk_009afd50_gm36d0 {
    char pad_0[4];
    u32 f_4;
};
extern unk_009afd50_gm36d0 g_009afd50_0;
void* fn_009afd50(void) {
    int v2;
    (&g_009afd50_0)->f_4 = (u32)((&g_009afd50_0)->f_4 + 1);
    if ((int)((&g_009afd50_0)->f_4) == (int)(0)) {
        (&g_009afd50_0)->f_4 = (u32)(1);
        v2 = (int)(1);
    } else {
        v2 = (int)((&g_009afd50_0)->f_4);
    }
    return (void*)(v2);
}

}
