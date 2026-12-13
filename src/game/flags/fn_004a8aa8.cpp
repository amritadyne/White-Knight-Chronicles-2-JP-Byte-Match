#include "wkc2.h"

extern "C" {

int fn_00031c3c(void*, u32, int, int);
int fn_00041b4c(void*);
void* fn_0037a39c(u32, int);
static int __attribute__((noinline)) stub_004a883c(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

struct unk_004a8aa8_gm598;
struct unk_004a8aa8_gm598_0;
struct unk_004a8aa8_gm598 {
    unk_004a8aa8_gm598_0* f_0;
};
struct unk_004a8aa8_gm598_0 {
    u32 f_0;
    u32 f_4;
    u32 f_8;
    u32 f_c;
};
extern unk_004a8aa8_gm598 g_004a8aa8_0;
int fn_004a8aa8(void* a0) {
    int t0;
    int t1;
    void* t2;
    int t3;
    unk_004a8aa8_gm598_0* v0;
    unk_004a8aa8_gm598_0* v1;
    int v2;
    v0 = (unk_004a8aa8_gm598_0*)((&g_004a8aa8_0)->f_0);
    t0 = stub_004a883c((void*)(v0));
    if ((int)((u32)(t0) & 0xff) != (int)(0)) {
        t1 = fn_00041b4c((void*)(a0));
        v0->f_4 = (u32)(t1);
        (&g_004a8aa8_0)->f_0->f_8 = (u32)(0);
        t2 = fn_0037a39c((u32)((&g_004a8aa8_0)->f_0->f_0), (int)(0));
        v1 = (unk_004a8aa8_gm598_0*)((&g_004a8aa8_0)->f_0);
        t3 = fn_00031c3c((void*)(t2), (u32)((u32)((&g_004a8aa8_0)->f_0->f_4) << 3), (int)(16), (int)(0));
        v1->f_c = (u32)(t3);
        v2 = (int)(1);
    } else {
        v2 = (int)(0);
    }
    return (int)(v2);
}

}
