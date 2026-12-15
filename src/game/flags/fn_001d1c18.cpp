#include "wkc2.h"

extern "C" {

static void* __attribute__((noinline)) stub_001d192c(void* p0, void* p1, int p2) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }

struct unk_001d1c18_a0 {
    char pad_0[1940];
    u32 f_794;
};
extern char g_001d1c18_0[];
u32 fn_001d1c18(unk_001d1c18_a0* a0) {
    void* t0;
    int v0;
    t0 = stub_001d192c((void*)(a0), (void*)(g_001d1c18_0), (int)(13));
    if ((int)(t0) != (int)(0)) {
        v0 = (int)((int)((int)((u32)(FIELD(u16, t0, 10)) << 6) - (int)((u32)(FIELD(u16, t0, 10)) << 3)) + (int)(a0->f_794));
    } else {
        v0 = (int)(0);
    }
    return (u32)(FIELD(u32, v0, 52));
}

}
