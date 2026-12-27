// flags -O2
#include "wkc2.h"

extern "C" {

static int __attribute__((noinline)) stub_00559934(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
void* fn_005604ec(void*, u16, void*);
void* fn_00562e6c(u32, int);
int fn_0059a0f4(void*);
void fn_00bc2f30(void*, int, int);

struct unk_00559a5c_g1660;
struct unk_00559a5c_g1660 {
    char pad_0[4];
    u8 f_4;
};
struct unk_00559a5c_a0 {
    u32 f_0;
};
extern unk_00559a5c_g1660 g_00559a5c_0;
int fn_00559a5c(unk_00559a5c_a0* a0) {
    void* t0;
    int t2;
    int t3;
    int t4;
    void* v11;
    int v12;
    t0 = fn_00562e6c((u32)(a0->f_0), (int)(0));
    fn_00bc2f30((void*)((&(&g_00559a5c_0)->f_4)), (int)(0), (int)(768));
    t2 = stub_00559934((void*)(a0));
    t3 = (int)fn_005604ec((void*)(t0), (u16)((u16)t2), (void*)((&(&g_00559a5c_0)->f_4)));
    if ((int)(t3) != (int)(0)) {
        v11 = (void*)((&(&g_00559a5c_0)->f_4));
        v12 = (int)(0);
        while ((t4 = fn_0059a0f4((void*)(v11)), (int)(t4) != (int)(637571351))) {
            if ((int)(t3) == (int)(v12 + 1)) {
                return (int)(0);
            }
            v11 = (void*)((char*)v11 + 4);
            v12 = (int)(v12 + 1);
        }
        return (int)(1);
    }
    return (int)(0);
}

}
