#include "wkc2.h"

extern "C" {

void fn_005c5238(void*, void*);
int fn_005c5558(void*, void*, int, int);
void fn_005c5da4(void*, void*);

void fn_00562708(int a0, int a1) {
    int t0;
    char l[1936] __attribute__((aligned(8)));
    int v11;
    void* v12;
    t0 = fn_005c5558((void*)(((int)(a0) + 131072) + 5180), (void*)(((char*)&l + 16)), (int)(a1), (int)(80));
    if ((int)(t0) != (int)(0)) {
        v11 = (int)(0);
        v12 = (void*)(((char*)&l + 16));
        do {
            fn_005c5238((void*)((&l)), (void*)(v12));
            fn_005c5da4((void*)(((int)(a0) + 131072) + 5180), (void*)((&l)));
            v11 = (int)(v11 + 1);
            v12 = (void*)((char*)v12 + 24);
        } while ((int)(t0) != (int)(v11));
    }
}

}
