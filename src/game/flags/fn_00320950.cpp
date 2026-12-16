#include "wkc2.h"

extern "C" {

void* fn_0040b90c(u32);

struct unk_00320950_gm1dec;
struct unk_00320950_gm1dec_0;
struct unk_00320950_gm1dec_0_6c;
struct unk_00320950_gm1dec_0_6c_8;
struct unk_00320950_gm1dec {
    unk_00320950_gm1dec_0* f_0;
};
struct unk_00320950_gm1dec_0 {
    char pad_0[108];
    unk_00320950_gm1dec_0_6c* f_6c;
};
struct unk_00320950_gm1dec_0_6c {
    char pad_0[8];
    unk_00320950_gm1dec_0_6c_8* f_8;
};
struct unk_00320950_gm1dec_0_6c_8 {
    char pad_0[260];
    u32 f_104;
};
extern unk_00320950_gm1dec g_00320950_0;
int fn_00320950(void) {
    void* t0;
    t0 = fn_0040b90c((u32)((&g_00320950_0)->f_0->f_6c->f_8->f_104));
    if ((int)(t0) != (int)(0)) {
        if ((int)(((u32)(FIELD(u32, t0, 2604)) >> 29) & 0x1) != (int)(0)) {
            return (int)(1);
        }
        return (int)((int)(((u32)(FIELD(u32, t0, 2604)) >> 28) & 0x1));
    }
    return (int)(0);
}

}
