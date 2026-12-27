#include "wkc2.h"
extern "C" {


static void* __attribute__((noinline,pure)) stub_0056ef0c(void* p0) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
void fn_00571b70(u32, void*, void*, void*);
void* fn_005a35f0(u8);

struct unk_0056f030_l;
struct unk_0056f030_l {
    u8 f_0;
    u8 f_1;
};
struct unk_0056f030_a0 {
    char pad_0[4];
    u32 f_4;
};
extern "C" void* fn_0056f030(unk_0056f030_a0* a0) {
    void* t0;
    void* t2;
    unk_0056f030_l l;
    t0 = stub_0056ef0c((void*)(a0));
    fn_00571b70((u32)(a0->f_4), (void*)(t0), (void*)((&l.f_0)), (void*)((&l.f_1)));
    t2 = fn_005a35f0((u8)(l.f_0));
    return (void*)(t2);
}
}
