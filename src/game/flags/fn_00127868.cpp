#include "wkc2.h"

extern "C" {

static void* __attribute__((noinline)) stub_0012723c(void* p0) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

struct unk_00127868_a0 {
    char pad_0[132];
    u8 f_84;
};
void* fn_00127868(unk_00127868_a0* a0) {
    void* t0;
    t0 = stub_0012723c((void*)((&a0->f_84)));
    return (void*)(t0);
}

}
