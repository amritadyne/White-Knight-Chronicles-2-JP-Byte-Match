// fn_001c80cc: its callee fn_001c7fc8 is a leaf that cannot throw, so the
// placeholder stays nothrow (the lifter makes local stubs of throw()
// functions may-throw).
#include "wkc2.h"

extern "C" {

void* fn_00032cc0(int, void*);
static void* __attribute__((noinline)) stub_001c7fc8(void* p0, int p1) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }

struct unk_001c80cc_a0 {
    char pad_0[15];
    u8 f_f;
};
void* fn_001c80cc(unk_001c80cc_a0* a0, u32 a1, int a2) throw() {
    void* t0;
    void* t1;
    t0 = stub_001c7fc8((void*)(a0), (int)(a2));
    t1 = fn_00032cc0((int)((int)a1), (void*)(t0));
    if ((int)(t1) != (int)(0)) {
        FIELD(u16, t1, 24) = (u16)(1);
        FIELD(u16, t1, 26) = (u16)((u32)((&a0->f_f)) & 0xfffffff0);
        FIELD(u32, t1, 20) = (u32)(a2);
    }
    return (void*)(t1);
}

}
