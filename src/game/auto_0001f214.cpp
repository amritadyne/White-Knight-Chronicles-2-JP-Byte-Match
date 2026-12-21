// fn_0001f324 by hand: a1 and a2 passed by address (their home slots in the
// caller's parameter area, permute.param_homes), then one early return.
#include "wkc2.h"

extern "C" {

static void* __attribute__((noinline)) stub_000194e4(void* p0, u32 p1) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
static void* __attribute__((noinline)) stub_000195f4(void* p0, void* p1, int p2) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }
static void* __attribute__((noinline)) stub_00019bd0(void* p0, u32 p1) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
static int __attribute__((noinline)) stub_00019cec(void* p0, void* p1, void* p2) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }

struct unk_0001f324_l;
struct unk_0001f324_l {
    char pad_0[72];
    u32 f_48;
    char pad_4c[4];
    u32 f_50;
};
int fn_0001f324(void* a0, u32 a1, u32 a2, int a3) {
    int t0;
    void* t1;
    void* t2;
    void* t3;
    unk_0001f324_l l;
    int v2;
    if ((int)(a3) != (int)(0)) {
        t0 = stub_00019cec((void*)(a0), (void*)((&a1)), (void*)((&a2)));
        if ((int)(a1) == (int)(-1)) {
            return (int)(-1);
        }
    }
    v2 = (int)(a1);
    t1 = stub_000194e4((void*)(a0), (u32)(((u32)(v2) >> 24)));
    if ((int)(t1) == (int)(0)) {
        return (int)(-1);
    }
    t2 = stub_00019bd0((void*)(t1), (u32)(((u32)(v2) >> 16) & 0xff));
    if ((int)(t2) == (int)(0)) {
        return (int)(-1);
    }
    t3 = stub_000195f4((void*)(a0), (void*)(t2), (int)((int)a2));
    if ((int)(t3) == (int)(0)) {
        return (int)(-1);
    }
    return (int)((int)FIELD(u32, t3, 4));
}

}
