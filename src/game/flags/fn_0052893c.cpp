#include "wkc2.h"

extern "C" {

void* fn_00096b70(void);
static void __attribute__((noinline)) stub_00528764(void* p0) { __asm__ volatile ("" : : "r"(p0)); }
int fn_00bc3a20(void*);
void fn_00bc3a40(void*);

struct unk_0052893c_a0 {
    char pad_0[1024];
    u32 f_400;
};
int fn_0052893c(unk_0052893c_a0* a0) {
    void* t0;
    int t1;
    void* t3;
    u32 v0;
    int v11;
    void* v12;
    t0 = fn_00096b70();
    t1 = fn_00bc3a20((void*)(t0));
    if ((int)(a0->f_400) != (int)(0)) {
        v0 = (u32)(a0->f_400);
        v11 = (int)(0);
        v12 = (void*)(a0);
        do {
            stub_00528764((void*)(v12));
            v0 = (u32)(a0->f_400);
            v11 = (int)(v11 + 1);
            v12 = (void*)((char*)v12 + 8);
        } while ((u32)(v0) > (u32)(v11));
    }
    t3 = fn_00096b70();
    fn_00bc3a40((void*)(t3));
    a0->f_400 = (u32)(0);
    return (int)(1);
}

}
