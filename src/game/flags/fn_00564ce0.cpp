#include "wkc2.h"

extern "C" {

void fn_005c6190(void*, void*);
int fn_005c621c(void*, void*, int, int);
void fn_005c7e7c(void*, void*);

void fn_00564ce0(int a0, int a1) {
    int t0;
    char l[2704] __attribute__((aligned(8)));
    int v11;
    void* v12;
    t0 = fn_005c621c((void*)(((int)(a0) + 131072) + -3368), (void*)(((char*)&l + 8)), (int)(a1), (int)(48));
    if ((int)(t0) != (int)(0)) {
        v11 = (int)(0);
        v12 = (void*)(((char*)&l + 8));
        do {
            fn_005c6190((void*)((&l)), (void*)(v12));
            fn_005c7e7c((void*)(((int)(a0) + 131072) + -3368), (void*)((&l)));
            v11 = (int)(v11 + 1);
            v12 = (void*)((char*)v12 + 56);
        } while ((int)(t0) != (int)(v11));
    }
}

}
