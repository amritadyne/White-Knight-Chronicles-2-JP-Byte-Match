#include "wkc2.h"

extern "C" {


struct unk_000a5ef8_gm72d0;
struct unk_000a5ef8_gm72d4;
struct unk_000a5ef8_gm72d0 {
    u32 f_0;
};
struct unk_000a5ef8_gm72d4 {
    u8 f_0;
    char pad_1[3];
    u32 f_4;
};
extern unk_000a5ef8_gm72d4 g_000a5ef8_0;
extern unk_000a5ef8_gm72d0 g_000a5ef8_1;
void* fn_000a5ef8(int a0) {
    if ((int)((&g_000a5ef8_0)->f_0) == (int)(0)) {
        return (void*)(0);
    }
    if ((int)((&g_000a5ef8_1)->f_0) != (int)(a0)) {
        return (void*)(0);
    }
    return (void*)((&g_000a5ef8_0)->f_4);
}

}
