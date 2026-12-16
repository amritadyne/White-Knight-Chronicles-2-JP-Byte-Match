#include "wkc2.h"

extern "C" {

static void* __attribute__((noinline)) stub_00852460(int p0, int p1) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
void* fn_00bc8960(void*, u32, int);

struct unk_00852584_gm771c;
struct unk_00852584_gm771c_0;
struct unk_00852584_gm771c_0_6c;
struct unk_00852584_gm771c_0_6c_8;
struct unk_00852584_gm771c {
    unk_00852584_gm771c_0* f_0;
};
struct unk_00852584_gm771c_0 {
    char pad_0[108];
    unk_00852584_gm771c_0_6c* f_6c;
};
struct unk_00852584_gm771c_0_6c {
    char pad_0[8];
    unk_00852584_gm771c_0_6c_8* f_8;
};
struct unk_00852584_gm771c_0_6c_8 {
    char pad_0[76];
    u32 f_4c;
};
extern unk_00852584_gm771c g_00852584_0;
void* fn_00852584(int a0, int a1) {
    void* t0;
    void* t1;
    u32 v0;
    t0 = stub_00852460((int)(a0), (int)(a1));
    v0 = (u32)((&g_00852584_0)->f_0->f_6c->f_8->f_4c);
    if ((int)(t0) != (int)(0)) {
        t1 = fn_00bc8960((void*)(v0), (u32)(FIELD(u32, t0, 4)), (int)(1));
        if ((int)(t1) != (int)(0)) {
            return (void*)(FIELD(u32, t1, 28));
        }
    }
    return (void*)(0);
}

}
