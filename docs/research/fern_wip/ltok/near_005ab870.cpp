// flags -O2
#include "wkc2.h"

extern "C" {

static int __attribute__((noinline)) stub_005aa354(int p0) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
int fn_005afd48(void*, void*);
void* fn_005b05c8(void*);
void* fn_005b0908(void*);

int fn_005ab870(void* a0, int a1, int a2) {
    void* t0;
    void* t1;
    void* t2;
    int t3;
    int v0;
    int v3;
    int v7;
    int v11;
    t0 = (void*)stub_005aa354((int)(a2));
    if ((u32)(FIELD(u32, t0, 112)) > (u32)(FIELD(u32, t0, 68))) {
        if ((int)(FIELD(u32, t0, 200)) != (int)(0)) {
            if ((int)((int)(FIELD(u32, t0, 200)) + (int)((u32)(FIELD(u32, t0, 68)) * 20)) != (int)(0)) {
                v0 = (int)((int)(FIELD(u32, t0, 200)) + (int)((u32)(FIELD(u32, t0, 68)) * 20));
                t1 = fn_005b0908((void*)(a0));
                t2 = fn_005b05c8((void*)(t1));
                t3 = fn_005afd48((void*)((char*)t0 + 8), (void*)(t2));
                FIELD(u32, v0, 16) = (u32)(t3);
                v3 = (int)(1);
            } else {
                v3 = (int)(0);
            }
            v7 = (int)(v3);
        } else {
            v7 = (int)(0);
        }
        v11 = (int)(v7);
    } else {
        v11 = (int)(0);
    }
    return (int)(v11);
}

}
