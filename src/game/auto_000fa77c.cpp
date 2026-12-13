#include "wkc2.h"

extern "C" {


struct unk_000fa77c_gm699c;
struct unk_000fa77c_gm699c_0;
struct unk_000fa77c_gm699c_0_78;
struct unk_000fa77c_gm699c {
    unk_000fa77c_gm699c_0* f_0;
};
struct unk_000fa77c_gm699c_0 {
    char pad_0[120];
    unk_000fa77c_gm699c_0_78* f_78;
};
struct unk_000fa77c_gm699c_0_78 {
    char pad_0[6048];
    u64 f_17a0;
};
extern unk_000fa77c_gm699c g_000fa77c_0;
u32 fn_000fa77c(void) {
    return (u32)((&g_000fa77c_0)->f_0->f_78->f_17a0 >> 63);
}

}
