#include "wkc2.h"

extern "C" {

void* fn_0003f9e4(void*);
void fn_0003fa18(void*);
int fn_0004fa30(void*, void*, void*);

struct unk_0006161c_gm7a24;
struct unk_0006161c_gm7a24 {
    u32 f_0;
};
struct unk_0006161c_a0 {
    char pad_0[8];
    u8 f_8;
};
extern unk_0006161c_gm7a24 g_0006161c_0;
int fn_0006161c(unk_0006161c_a0* a0) {
    void* t0;
    void* t1;
    int t3;
    void* v0;
    u32 v1;
    v0 = (void*)((&a0->f_8));
    if ((int)((&g_0006161c_0)->f_0) != (int)(0)) {
        v1 = (u32)((&g_0006161c_0)->f_0);
        t0 = fn_0003f9e4((void*)(a0));
        t1 = fn_0003f9e4((void*)(v0));
        fn_0003fa18((void*)((char*)v0 + 8));
        t3 = fn_0004fa30((void*)(v1), (void*)(t0), (void*)(t1));
    }
    return (int)(0);
}

}
