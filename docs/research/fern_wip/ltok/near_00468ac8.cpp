// flags -O2
#include "wkc2.h"

extern "C" {

static void* __attribute__((noinline)) stub_0045ef34(int p0) { void* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static void* __attribute__((noinline)) stub_00468a20(int p0, void* p1, int p2) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }

int fn_00468ac8(int a0) {
    int t0;
    void* t1;
    int v11;
    int v12;
    int v13;
    int v14;
    t0 = (int)stub_0045ef34((int)(a0));
    if ((int)(t0) != (int)(0)) {
        v11 = (int)(0);
        v12 = (int)(a0);
        v13 = (int)(t0);
        v14 = (int)(0);
        for (;;) {
            t1 = stub_00468a20((int)(v12), (void*)(v14), (int)(1));
            if ((int)(t1) != (int)(0)) {
                if ((int)(FIELD(u8, t1, 9)) != (int)(10)) {
                    if ((int)(v13) != (int)(v14 + 1)) {
                        v14 = (int)(v14 + 1);
                        continue;
                    }
                    return (int)(1);
                }
                FIELD(u32, t1, 16) = (u32)(v11);
                FIELD(u32, t1, 12) = (u32)(v11);
            }
            if ((int)(v13) != (int)(v14 + 1)) {
                v14 = (int)(v14 + 1);
                continue;
            }
            return (int)(1);
            v14 = (int)(v14 + 1);
            if ((int)(v13) == (int)(v14)) {
                break;
            }
        }
        return (int)(1);
    }
    return (int)(1);
}

}
