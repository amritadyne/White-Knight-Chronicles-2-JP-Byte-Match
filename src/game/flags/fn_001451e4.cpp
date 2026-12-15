#include "wkc2.h"

extern "C" {

int fn_000fde80(u32, int, int, int, void*, int, int);

struct unk_001451e4_gm6268;
struct unk_001451e4_gm6268_0;
struct unk_001451e4_gm6268 {
    unk_001451e4_gm6268_0* f_0;
};
struct unk_001451e4_gm6268_0 {
    char pad_0[128];
    u32 f_80;
};
extern unk_001451e4_gm6268 g_001451e4_0;
u8 fn_001451e4(void* a0) {
    int t0;
    int v0;
    if ((int)(FIELD(u32, (int)((&g_001451e4_0)->f_0->f_80) + 851968, 4044)) != (int)(0)) {
        v0 = (int)(FIELD(u32, (int)((&g_001451e4_0)->f_0->f_80) + 851968, 4044) + 21216);
    } else {
        v0 = (int)(0);
    }
    t0 = fn_000fde80((u32)((&g_001451e4_0)->f_0->f_80), (int)(0), (int)(4155), (int)(8), (void*)(a0), (int)(2), (int)((int)FIELD(u32, v0, 20932)));
    return (u8)((u8)t0);
}

}
