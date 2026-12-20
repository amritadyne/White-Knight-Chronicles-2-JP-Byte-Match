#include "wkc2.h"

extern "C" {

int fn_00041b4c(void*);
static void* __attribute__((noinline)) stub_0045e7bc(void* p0) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

struct unk_004610cc_gma30;
struct unk_004610cc_gma30_0;
struct unk_004610cc_gma30 {
    unk_004610cc_gma30_0* f_0;
};
struct unk_004610cc_gma30_0 {
    u32 f_0;
};
extern unk_004610cc_gma30 g_004610cc_0;
int fn_004610cc(void* a0) {
    void* t0;
    int t1;
    t0 = stub_0045e7bc((void*)((&g_004610cc_0)->f_0));
    if ((int)(t0) != (int)(0)) {
        t1 = fn_00041b4c((void*)(a0));
        if ((int)((&g_004610cc_0)->f_0->f_0) != (int)(6)) {
            if ((int)((&g_004610cc_0)->f_0->f_0) != (int)(7)) {
                return (int)(1);
            }
            FIELD(u8, t0, 92) = (u8)(t1);
            return (int)(1);
        }
        FIELD(u8, t0, 116) = (u8)(t1);
        return (int)(1);
    }
    return (int)(0);
}

}
