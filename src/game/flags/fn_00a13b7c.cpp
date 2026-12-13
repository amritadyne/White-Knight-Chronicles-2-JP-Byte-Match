#include "wkc2.h"

extern "C" {

int fn_00a349dc(void*);

struct unk_00a13b7c_gm2b10;
struct unk_00a13b7c_gm2b10 {
    u32 f_0;
};
extern unk_00a13b7c_gm2b10 g_00a13b7c_0;
void fn_00a13b7c(int a0, int a1) {
    int t0;
    if ((u32)(a1) <= (u32)(255)) {
        if ((int)(a0) != (int)(0)) {
            t0 = fn_00a349dc((void*)((int)((u32)(a1) << 2) + (int)((&g_00a13b7c_0)->f_0)));
        }
    }
}

}
