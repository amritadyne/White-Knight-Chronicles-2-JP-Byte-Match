#include "wkc2.h"

extern "C" {


struct unk_009afd24_gm36d0;
struct unk_009afd24_gm36d0 {
    u32 f_0;
};
extern unk_009afd24_gm36d0 g_009afd24_0;
void* fn_009afd24(void) {
    int v2;
    (&g_009afd24_0)->f_0 = (u32)((&g_009afd24_0)->f_0 + 1);
    if ((int)((&g_009afd24_0)->f_0) == (int)(0)) {
        (&g_009afd24_0)->f_0 = (u32)(1);
        v2 = (int)(1);
    } else {
        v2 = (int)((&g_009afd24_0)->f_0);
    }
    return (void*)(v2);
}

}
