#include "wkc2.h"

extern "C" {


struct unk_00a90300_gm16c8;
struct unk_00a90300_gm16c8 {
    char pad_0[8];
    double f_8;
    double f_10;
    double f_18;
    double f_20;
};
extern unk_00a90300_gm16c8 g_00a90300_0;
float fn_00a90300(int a0) {
    if ((int)(a0) != (int)(1)) {
        if ((int)(a0) > (int)(1)) {
            if ((int)(a0) != (int)(2)) {
                if ((int)(a0) != (int)(3)) {
                    return (float)(0.0f);
                }
                return (float)((float)((&g_00a90300_0)->f_20));
            }
            return (float)((float)((&g_00a90300_0)->f_18));
        }
        if ((int)(a0) != (int)(0)) {
            return (float)(0.0f);
        }
        return (float)((float)((&g_00a90300_0)->f_8));
    }
    return (float)((float)((&g_00a90300_0)->f_10));
}

}
