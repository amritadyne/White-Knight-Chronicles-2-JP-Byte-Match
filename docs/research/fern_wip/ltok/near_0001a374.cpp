// flags -O2
#include "wkc2.h"

extern "C" {

void* fn_00bc2fc0(int, void*);

extern char g_0001a374_0[];
extern char g_0001a374_1[];
extern char g_0001a374_2[];
extern char g_0001a374_3[];
extern char g_0001a374_4[];
int fn_0001a374(int a0) {
    int t0;
    int t1;
    int t2;
    int t3;
    int t4;
    t0 = (int)fn_00bc2fc0((int)(a0), (void*)(g_0001a374_0));
    if ((int)(t0) == (int)(0)) {
        return (int)(4);
    }
    t1 = (int)fn_00bc2fc0((int)(a0), (void*)(g_0001a374_1));
    if ((int)(t1) == (int)(0)) {
        return (int)(14);
    }
    t2 = (int)fn_00bc2fc0((int)(a0), (void*)(g_0001a374_2));
    if ((int)(t2) == (int)(0)) {
        return (int)(2);
    }
    t3 = (int)fn_00bc2fc0((int)(a0), (void*)(g_0001a374_3));
    if ((int)(t3) == (int)(0)) {
        return (int)(15);
    }
    t4 = (int)fn_00bc2fc0((int)(a0), (void*)(g_0001a374_4));
    return (int)((int)((u32)((int)(-__builtin_abs((int)(t4))) >> 31) | 0x6));
}

}
