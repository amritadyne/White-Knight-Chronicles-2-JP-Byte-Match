#include "wkc2.h"

extern "C" {

int fn_00032510_2(int, void*);
void* fn_00032510(int, void*);
int fn_00bc2f30(void*, int, int);

struct unk_0041eb68_gmcb4;
struct unk_0041eb68_gmcb4 {
    u8 f_0;
};
struct unk_0041eb68_a1 {
    char pad_0[4];
    u32 f_4;
};
extern unk_0041eb68_gmcb4 g_0041eb68_0;
int fn_0041eb68(void* a0, unk_0041eb68_a1* a1) {
    void* t0;
    int t1;
    int t2;
    if ((int)(a1->f_4) != (int)(0)) {
        t0 = fn_00032510((int)(3960), (void*)(a1->f_4));
        if ((int)(t0) != (int)(0)) {
            t1 = fn_00bc2f30((void*)(t0), (int)(0), (int)(3957));
        }
        FIELD(void*, a0, 4) = (void*)(t0);
        if ((int)(a1->f_4) != (int)(0)) {
            t2 = fn_00032510_2((int)(1), (void*)(a1->f_4));
            FIELD(u32, a0, 8) = (u32)(t2);
        }
    }
    fn_00bc2f30((void*)(FIELD(u32, a0, 4)), (int)(0), (int)(3960));
    FIELD(u8, FIELD(u32, a0, 8), 0) = (u8)(0);
    (&g_0041eb68_0)->f_0 = (u8)(0);
    return (int)(1);
}

}
