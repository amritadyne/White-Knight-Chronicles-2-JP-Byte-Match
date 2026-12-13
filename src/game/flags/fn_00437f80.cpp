#include "wkc2.h"

extern "C" {

int fn_00041b4c(void*);
static void* __attribute__((noinline)) stub_004364f0(u32 p0) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
static int __attribute__((noinline)) stub_00436534(u32 p0, int p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }

struct unk_00437f80_gmb9c;
struct unk_00437f80_gmb9c {
    u32 f_0;
};
struct unk_00437f80_a0 {
    char pad_0[8];
    u8 f_8;
};
extern unk_00437f80_gmb9c g_00437f80_0;
int fn_00437f80(unk_00437f80_a0* a0) {
    int t0;
    void* t1;
    int t2;
    int t3;
    int t4;
    u32 v0;
    v0 = (u32)((&g_00437f80_0)->f_0);
    t0 = stub_00436534((u32)(v0), (int)(-1));
    if ((int)((u32)(t0) & 0xff) == (int)(0)) {
        return (int)(0);
    }
    t1 = stub_004364f0((u32)(v0));
    if ((int)(t1) == (int)(0)) {
        return (int)(0);
    }
    t2 = fn_00041b4c((void*)(a0));
    t3 = fn_00041b4c((void*)((&a0->f_8)));
    t4 = fn_00041b4c((void*)((char*)(&a0->f_8) + 8));
    FIELD(u8, t1, 2) = (u8)(t2);
    FIELD(u8, t1, 3) = (u8)(t3);
    FIELD(u16, t1, 0) = (u16)((u32)(t4) & 0xff);
    return (int)(1);
}

}
