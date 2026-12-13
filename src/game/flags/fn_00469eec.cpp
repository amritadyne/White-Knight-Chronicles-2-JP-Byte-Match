#include "wkc2.h"

extern "C" {

void* fn_000769b4(void*, void*, int, int, int, int);
static void* __attribute__((noinline)) stub_0046779c(void* p0, void* p1, u8 p2) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }
void fn_00bc67f0(int, void*);

struct unk_00469eec_l;
struct unk_00469eec_l {
    vec f_0;
};
extern char g_00469eec_0[];
void* fn_00469eec(void* a0, int a1, int a2) {
    void* t1;
    void* t2;
    unk_00469eec_l l;
    l.f_0 = (vector float){0, 0, 0, 0};
    fn_00bc67f0((int)(a1), (void*)((&l)));
    t1 = fn_000769b4((void*)(g_00469eec_0), (void*)((&l)), (int)(0), (int)(-1), (int)(0), (int)(0));
    t2 = stub_0046779c((void*)(a0), (void*)(t1), (u8)((u8)a2));
    return (void*)(t2);
}

}
