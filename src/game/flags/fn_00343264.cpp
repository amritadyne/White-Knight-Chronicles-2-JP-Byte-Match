#include "wkc2.h"

extern "C" {

int fn_001242c0(void*, int, int, int);
void* fn_003f4c58(u32);
int fn_0054bb74(void);

struct unk_00343264_gm1b78;
struct unk_00343264_gm1b78_0;
struct unk_00343264_gm1b78_0_6c;
struct unk_00343264_gm1b78_0_6c_8;
struct unk_00343264_gm1b78 {
    unk_00343264_gm1b78_0* f_0;
};
struct unk_00343264_gm1b78_0 {
    char pad_0[108];
    unk_00343264_gm1b78_0_6c* f_6c;
    char pad_70[16];
    u32 f_80;
};
struct unk_00343264_gm1b78_0_6c {
    char pad_0[8];
    unk_00343264_gm1b78_0_6c_8* f_8;
};
struct unk_00343264_gm1b78_0_6c_8 {
    char pad_0[284];
    u32 f_11c;
};
extern unk_00343264_gm1b78 g_00343264_0;
int fn_00343264(void) {
    int t0;
    void* t1;
    int v0;
    t0 = fn_0054bb74();
    if ((int)((u32)(t0) & 0xff) == (int)(0)) {
        return (int)(1);
    }
    t1 = fn_003f4c58((u32)((&g_00343264_0)->f_0->f_6c->f_8->f_11c));
    FIELD(u8, t1, 116) = (u8)(1);
    if ((int)(FIELD(u32, (int)((&g_00343264_0)->f_0->f_80) + 851968, 4044)) != (int)(0)) {
        v0 = (int)((char*)FIELD(u32, (int)((&g_00343264_0)->f_0->f_80) + 851968, 4044) + 21216);
    } else {
        v0 = (int)(0);
    }
    if ((int)((u32)(FIELD(u32, v0, 2012)) & 0x4) == (int)(0)) {
        return (int)(1);
    }
    fn_001242c0((void*)(FIELD(u32, (int)((&g_00343264_0)->f_0->f_80) + 851968, 4044)), (int)(0), (int)(0), (int)(0));
    return (int)(1);
}

}
