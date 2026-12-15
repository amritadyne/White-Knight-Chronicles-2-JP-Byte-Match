#include "wkc2.h"

extern "C" {

int fn_00bc97a0(u32, void*);

struct unk_00a7b988_gm1b04;
struct unk_00a7b988_gm1b04 {
    char pad_0[64];
    u32 f_40;
    u32 f_44;
};
extern unk_00a7b988_gm1b04 g_00a7b988_0;
int fn_00a7b988(void* a0) {
    int t0;
    u32 v0;
    u32 v1;
    int v13;
    int v14;
    if ((int)((&g_00a7b988_0)->f_44) > (int)(0)) {
        v0 = (u32)((&g_00a7b988_0)->f_44);
        v1 = (u32)((&g_00a7b988_0)->f_40);
        v13 = (int)(0);
        v14 = (int)(0);
        while ((t0 = fn_00bc97a0((u32)(FIELD(u32, (int)(v14) + (int)(v1), 0)), (void*)(a0)), (int)(t0) != (int)(0))) {
            if ((int)(v0) == (int)(v13 + 1)) {
                return (int)(-1);
            }
            v13 = (int)(v13 + 1);
            v14 = (int)(v14 + 148);
        }
        return (int)(v13);
    }
    return (int)(-1);
}

}
