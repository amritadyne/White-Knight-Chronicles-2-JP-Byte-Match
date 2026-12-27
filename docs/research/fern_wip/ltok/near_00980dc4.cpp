// flags -O2
#include "wkc2.h"

extern "C" {

int fn_00b2e380(void*, void*);
u32 fn_00b2e4dc(int, int);

struct unk_00980dc4_gm3dc8;
struct unk_00980dc4_gm3dc8 {
    char pad_0[4];
    u32 f_4;
};
extern unk_00980dc4_gm3dc8 g_00980dc4_0;
void* fn_00980dc4(void* a0) {
    void* t0;
    int t1;
    u32 v0;
    void* v1;
    void* v5;
    void* v7;
    (&g_00980dc4_0)->f_4 = (u32)(0);
    t0 = (void*)fn_00b2e4dc((int)(1), (int)(8));
    if ((int)(t0) != (int)(0)) {
        FIELD(u8, t0, 0) = (u8)(0);
        v0 = (u32)(FIELD(u32, a0, 0));
        if ((int)(FIELD(u32, a0, 4)) != (int)(0)) {
            if ((int)(FIELD(u32, a0, 0)) == (int)(0)) {
                v1 = (void*)(FIELD(u32, a0, 4));
                FIELD(void*, a0, 4) = (void*)(t0);
                FIELD(u32, a0, 0) = (u32)(1);
                return (void*)(v1);
            }
            t1 = fn_00b2e380((void*)(FIELD(u32, a0, 4)), (void*)(v0));
            FIELD(void*, a0, 4) = (void*)(t0);
            FIELD(u32, a0, 0) = (u32)(1);
            return (void*)(t1);
        }
        v5 = (void*)(FIELD(u32, a0, 4));
        FIELD(void*, a0, 4) = (void*)(t0);
        FIELD(u32, a0, 0) = (u32)(1);
        v7 = (void*)(v5);
    } else {
        v7 = (void*)(t0);
    }
    return (void*)(v7);
}

}
