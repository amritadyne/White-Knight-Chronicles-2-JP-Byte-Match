// flags -O2
#include "wkc2.h"

extern "C" {

void wkc2_may_throw(void);
static int __attribute__((noinline)) stub_005c3e58(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static int __attribute__((noinline)) stub_005c3ea8(void* p0) { wkc2_may_throw(); int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
static void* __attribute__((noinline)) stub_005c41ac(void* p0, void* p1, void* p2, int p3) { void* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }

struct guard_005c4230 { guard_005c4230() {} ~guard_005c4230() {} };
int fn_005c4230(int a0, void* a1, void* a2, vector float q0, vector float q1, vector float q2, vector float q3, vector float q4, vector float q5, vector float q6, vector float q7, vector float q8, vector float q9, vector float q10, vector float q11) {
    guard_005c4230 _g;
    int t1;
    int t2;
    char l[512] __attribute__((aligned(8)));
    void* v11;
    int v35;
    void* v36;
    v11 = (void*)((&l));
    do {
        stub_005c3e58((void*)(v11));
        v11 = (void*)((char*)v11 + 8);
    } while ((int)(v11) != (int)(((char*)&l + 512)));
    t1 = (int)stub_005c41ac((void*)(a2), (void*)(a1), (void*)((&l)), (int)(64));
    if ((int)(t1) != (int)(0)) {
        v35 = (int)(0);
        v36 = (void*)((&l));
        while ((t2 = stub_005c3ea8((void*)(v36)), (int)((u32)(t2) & 0xff) != (int)(0))) {
            if ((int)(t1) == (int)(v35 + 1)) {
                return (int)(1);
            }
            v35 = (int)(v35 + 1);
            v36 = (void*)((char*)v36 + 8);
        }
        return (int)(0);
    }
    return (int)(1);
}

}
