#include "wkc2.h"

extern "C" {

int fn_00041bd0(void*);
static void* __attribute__((noinline)) stub_0045e890(void* p0) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

struct unk_004664d8_gma30;
struct unk_004664d8_gma30_0;
struct unk_004664d8_gma30 {
    unk_004664d8_gma30_0* f_0;
};
struct unk_004664d8_gma30_0 {
    u32 f_0;
};
extern unk_004664d8_gma30 g_004664d8_0;
int fn_004664d8(void* a0) {
    void* t0;
    int t1;
    t0 = stub_0045e890((void*)((&g_004664d8_0)->f_0));
    if ((int)(t0) != (int)(0)) {
        t1 = fn_00041bd0((void*)(a0));
        if ((int)((&g_004664d8_0)->f_0->f_0) != (int)(11)) {
            if ((int)((&g_004664d8_0)->f_0->f_0) != (int)(12)) {
                return (int)(1);
            }
            FIELD(u32, t0, 80) = (u32)(t1);
            return (int)(1);
        }
        FIELD(u32, t0, 80) = (u32)(t1);
        return (int)(1);
    }
    return (int)(0);
}

}
