// flags -O2
#include "wkc2.h"

extern "C" {

void* fn_000769b4(void*, void*, int, int, int, int);
static void* __attribute__((noinline)) stub_006ae4f0(void* p0, void* p1) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
void fn_00bc2f30(void*, int, int);
int fn_00bc3120(void*, void*, int);
void fn_00bc3200(void*, void*);

struct unk_006c93e0_l;
struct unk_006c93e0_g41fc;
struct unk_006c93e0_l {
    vec f_0;
    vec f_10;
    u64 f_20;
    char pad_end[256];
};
struct unk_006c93e0_g41fc {
    char pad_0[1216];
    u64 f_4c0;
    u64 f_4c8;
};
extern unk_006c93e0_g41fc g_006c93e0_0;
extern char g_006c93e0_1[];
extern char g_006c93e0_2[];
void* fn_006c93e0(void* a0, int a1) {
    void* t3;
    void* t4;
    unk_006c93e0_l l;
    l.f_20 = (u64)((&g_006c93e0_0)->f_4c0);
    fn_00bc2f30((void*)(((char*)&l + 48)), (int)(0), (int)(240));
    l.f_10 = (vector float){0, 0, 0, 0};
    l.f_0 = (vector float){0, 0, 0, 0};
    fn_00bc3120((void*)((&l)), (void*)(g_006c93e0_1), (int)((int)(short)(a1 + 1)));
    fn_00bc3200((void*)((&l.f_20)), (void*)((&l)));
    t3 = fn_000769b4((void*)(g_006c93e0_2), (void*)((&l.f_20)), (int)(0), (int)(-1), (int)(0), (int)(0));
    t4 = stub_006ae4f0((void*)(a0), (void*)(t3));
    return (void*)(t4);
}

}
