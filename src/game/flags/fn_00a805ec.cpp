#include "wkc2.h"

extern "C" {


struct unk_00a805ec_gm1a20;
struct unk_00a805ec_gm1a20 {
    char pad_0[20];
    u32 f_14;
};
extern unk_00a805ec_gm1a20 g_00a805ec_0;
void* fn_00a805ec(int a0) {
    return (void*)((int)((int)(FIELD(u32, (int)((int)((u32)(a0) << 2) + (int)((u32)(a0) << 5)) + (int)((&g_00a805ec_0)->f_14), 16)) + (int)(FIELD(u32, (int)((int)((u32)(a0) << 2) + (int)((u32)(a0) << 5)) + (int)((&g_00a805ec_0)->f_14), 20))) + (int)(FIELD(u32, (int)((int)((u32)(a0) << 2) + (int)((u32)(a0) << 5)) + (int)((&g_00a805ec_0)->f_14), 28)));
}

}
