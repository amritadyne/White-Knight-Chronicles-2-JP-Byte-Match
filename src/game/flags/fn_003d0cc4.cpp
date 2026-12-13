#include "wkc2.h"

extern "C" {

void* fn_000769b4(void*, void*, int, int, int, int);
static void* __attribute__((noinline)) stub_003ca288(void* p0, void* p1) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
void fn_00bc67f0(u16, void*);

struct unk_003d0cc4_l;
struct unk_003d0cc4_l {
    vec f_0;
};
extern char g_003d0cc4_0[];
void* fn_003d0cc4(void* a0, int a1) {
    void* t1;
    void* t2;
    unk_003d0cc4_l l;
    l.f_0 = (vector float){0, 0, 0, 0};
    fn_00bc67f0((u16)((u16)a1), (void*)((&l)));
    t1 = fn_000769b4((void*)(g_003d0cc4_0), (void*)((&l)), (int)(0), (int)(-1), (int)(0), (int)(0));
    t2 = stub_003ca288((void*)(a0), (void*)(t1));
    return (void*)(t2);
}

}
