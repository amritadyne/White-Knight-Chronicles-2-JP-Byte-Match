// flags -O2
#include "wkc2.h"

extern "C" {

void* fn_00048e64(void*, int, int);
u32 fn_0004dd74(void*, void*, void*, int, void*, void*);
u64 fn_0004e6c8(void*, void*, void*, int, int);

struct unk_006891bc_l;
struct unk_006891bc_l {
    u16 f_0;
    u16 f_2;
};
void fn_006891bc(int a0, void* a1, void* a2, int a3, int a4, int a5) {
    void* t0;
    int t1;
    void* t2;
    unk_006891bc_l l;
    int v3;
    int v4;
    if ((int)(a5) != (int)(0)) {
        t0 = fn_00048e64((void*)(a1), (int)(149), (int)(0));
        t1 = fn_0004dd74((void*)(a1), (void*)(a2), (void*)(t0), (int)(1), (void*)((&l)), (void*)((&l.f_2)));
        v3 = (int)((int)(a4) - (int)((int)((float)(int)(l.f_2) * 0.5f)));
        v4 = (int)((int)(a3) - (int)((int)((float)(int)(l.f_0) * 0.5f)));
    } else {
        v3 = (int)(a4);
        v4 = (int)(a3);
    }
    t2 = fn_00048e64((void*)(a1), (int)(148), (int)(0));
    fn_0004e6c8((void*)(a1), (void*)(a2), (void*)(t2), (int)((int)(short)(v4)), (int)((int)(short)(v3)));
}

}
