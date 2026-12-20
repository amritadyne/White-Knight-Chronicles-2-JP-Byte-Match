#include "wkc2.h"

extern "C" {

void* fn_0054bbbc(void);
void fn_00bc3120(void*, void*, void*, void*, void*);

extern char g_005b3f70_0[];
void* fn_005b3f70(void* a0, void* a1, void* a2) {
    void* t0;
    t0 = fn_0054bbbc();
    fn_00bc3120((void*)(a0), (void*)(g_005b3f70_0), (void*)(t0), (void*)(a1), (void*)(a2));
    return (void*)(a0);
}

}
