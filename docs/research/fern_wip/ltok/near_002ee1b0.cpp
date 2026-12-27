// flags -O2
#include "wkc2.h"

extern "C" {

void* fn_0047e0d4(void*, void*);
int fn_0047e3e8(void*, void*);

struct unk_002ee1b0_gm23bc;
struct unk_002ee1b0_gm23bc_0;
struct unk_002ee1b0_gm23bc_0_6c;
struct unk_002ee1b0_gm23bc_0_6c_8;
struct unk_002ee1b0_gm23bc {
    unk_002ee1b0_gm23bc_0* f_0;
};
struct unk_002ee1b0_gm23bc_0 {
    char pad_0[108];
    unk_002ee1b0_gm23bc_0_6c* f_6c;
};
struct unk_002ee1b0_gm23bc_0_6c {
    char pad_0[8];
    unk_002ee1b0_gm23bc_0_6c_8* f_8;
};
struct unk_002ee1b0_gm23bc_0_6c_8 {
    char pad_0[36];
    u32 f_24;
};
extern unk_002ee1b0_gm23bc g_002ee1b0_0;
int fn_002ee1b0(int a0, void* a1) {
    void* t0;
    void* t1;
    void* v0;
    if ((int)(a1) != (int)(0)) {
        if ((int)((&g_002ee1b0_0)->f_0->f_6c) != (int)(0)) {
            if ((int)((&g_002ee1b0_0)->f_0->f_6c->f_8) != (int)(0)) {
                if ((int)((&g_002ee1b0_0)->f_0->f_6c->f_8->f_24) != (int)(0)) {
                    v0 = (void*)((&g_002ee1b0_0)->f_0->f_6c->f_8->f_24);
                    t0 = fn_0047e0d4((void*)(v0), (void*)(a1));
                    if ((int)(t0) != (int)(0)) {
                        return (int)((int)((u32)(FIELD(u8, t0, 8)) ^ 0x1));
                    }
                    t1 = (void*)fn_0047e3e8((void*)(v0), (void*)(a1));
                    if ((int)(t1) != (int)(0)) {
                        return (int)((int)((u32)(FIELD(u8, t1, 8)) ^ 0x1));
                    }
                }
            }
        }
    }
    return (int)(1);
}

}
