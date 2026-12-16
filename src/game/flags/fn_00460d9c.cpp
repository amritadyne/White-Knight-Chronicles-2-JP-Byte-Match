#include "wkc2.h"

extern "C" {

int fn_00041b4c(void*);
static void* __attribute__((noinline)) stub_0045e890(void* p0) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

struct unk_00460d9c_gma30;
struct unk_00460d9c_gma30_0;
struct unk_00460d9c_gma30 {
    unk_00460d9c_gma30_0* f_0;
};
struct unk_00460d9c_gma30_0 {
    u32 f_0;
};
extern unk_00460d9c_gma30 g_00460d9c_0;
int fn_00460d9c(void* a0) {
    void* t0;
    int t1;
    t0 = stub_0045e890((void*)((&g_00460d9c_0)->f_0));
    if ((int)(t0) != (int)(0)) {
        t1 = fn_00041b4c((void*)(a0));
        if ((u32)((&g_00460d9c_0)->f_0->f_0 + -4) > (u32)(3)) {
            return (int)(1);
        }
        FIELD(u8, t0, 55) = (u8)(t1);
        return (int)(1);
    }
    return (int)(0);
}

}
