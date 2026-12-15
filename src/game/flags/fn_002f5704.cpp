#include "wkc2.h"

extern "C" {

void fn_0080dc0c(u32);

struct unk_002f5704_gm23d0;
struct unk_002f5704_gm23d0_0;
struct unk_002f5704_gm23d0_0_68;
struct unk_002f5704_gm23d0 {
    unk_002f5704_gm23d0_0* f_0;
};
struct unk_002f5704_gm23d0_0 {
    char pad_0[104];
    unk_002f5704_gm23d0_0_68* f_68;
};
struct unk_002f5704_gm23d0_0_68 {
    char pad_0[8];
    u32 f_8;
};
struct unk_002f5704_a0 {
    char pad_0[704];
    u64 f_2c0;
};
extern unk_002f5704_gm23d0 g_002f5704_0;
void fn_002f5704(unk_002f5704_a0* a0) {
    a0->f_2c0 = (u64)(((((unsigned long long)(((((unsigned long long)(a0->f_2c0) << 35) | ((unsigned long long)(a0->f_2c0) >> 29)) & 0x7fffffffffffffffULL)) << 29) | ((unsigned long long)(((((unsigned long long)(a0->f_2c0) << 35) | ((unsigned long long)(a0->f_2c0) >> 29)) & 0x7fffffffffffffffULL)) >> 35)) & 0xffffffffffffffffULL));
    fn_0080dc0c((u32)((&g_002f5704_0)->f_0->f_68->f_8));
}

}
