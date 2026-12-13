#include "wkc2.h"

extern "C" {

int fn_00bc8890(void*, void*, int, int, int);
void* fn_00bcdcc0(void*);

struct unk_00a44684_l;
struct unk_00a44684_l {
    u64 f_0;
};
extern char g_00a44684_0[];
u32 fn_00a44684(void* a0) {
    void* t0;
    int t1;
    unk_00a44684_l l;
    int v0;
    if ((int)(a0) != (int)(0)) {
        l.f_0 = (u64)(0);
        t0 = fn_00bcdcc0((void*)((&l)));
        t1 = fn_00bc8890((void*)(a0), (void*)(g_00a44684_0), (int)((int)FIELD(u32, t0, 8)), (int)((int)FIELD(u32, t0, 4)), (int)((int)FIELD(u32, t0, 0)));
        v0 = (int)(0);
    } else {
        v0 = (int)(2);
    }
    return (u32)((u32)(v0) & 0x2);
}

}
