#include "wkc2.h"

extern "C" {

struct bv_u320_u324_s8 { u32 f_0; u32 f_4; };
static void* __attribute__((noinline)) stub_0003fdbc(void* p0) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
void fn_00bc36c0(void*, void*, void*);

extern char g_0003fedc_0[];
extern char g_0003fedc_1[];
int fn_0003fedc(bv_u320_u324_s8 a0, void* a1) {
    void* t0;
    if ((int)(a0.f_0) == (int)(0)) {
        return (int)((int)a0.f_4);
    }
    t0 = stub_0003fdbc((void*)(a1));
    fn_00bc36c0((void*)(g_0003fedc_1), (void*)(g_0003fedc_0), (void*)(t0));
    return (int)(0);
}

}
