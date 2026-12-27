// flags -O2
#include "wkc2.h"

extern "C" {

void* fn_00b98224(void*, void*);

extern char g_00bbece4_0[];
void* fn_00bbece4(int a0, void* a1) {
    int t0;
    if ((int)(a1) == (int)(0)) {
        return (void*)(g_00bbece4_0);
    }
    t0 = (int)fn_00b98224((void*)(a1), (void*)(g_00bbece4_0));
    if ((int)(t0) == (int)(0)) {
        return (void*)(g_00bbece4_0);
    }
    return (void*)(0);
}

}
