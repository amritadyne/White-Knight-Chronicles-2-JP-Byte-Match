#include "wkc2.h"

extern "C" {

int fn_00041b4c(void*);
static int __attribute__((noinline)) stub_004aaec8(u32 p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
static void* __attribute__((noinline)) stub_004ab0e0(u32 p0) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

struct unk_004ab9e0_gm570;
struct unk_004ab9e0_gm570 {
    u32 f_0;
};
extern unk_004ab9e0_gm570 g_004ab9e0_0;
int fn_004ab9e0(void* a0) {
    int t0;
    void* t1;
    int t2;
    u32 v0;
    int v1;
    v0 = (u32)((&g_004ab9e0_0)->f_0);
    t0 = stub_004aaec8((u32)(v0));
    if ((int)((u32)(t0) & 0xff) != (int)(0)) {
        t1 = stub_004ab0e0((u32)(v0));
        t2 = fn_00041b4c((void*)(a0));
        FIELD(u32, t1, 32) = (u32)(61);
        FIELD(u32, t1, 44) = (u32)(64);
        FIELD(u32, t1, 36) = (u32)(0);
        FIELD(u32, t1, 40) = (u32)(63);
        FIELD(u32, t1, 0) = (u32)(t2);
        v1 = (int)(1);
    } else {
        v1 = (int)(0);
    }
    return (int)(v1);
}

}
