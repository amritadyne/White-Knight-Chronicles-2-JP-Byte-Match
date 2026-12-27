// flags -O2
#include "wkc2.h"

extern "C" {

void* fn_00048e64(int, int, int);
void fn_0004dfc8(int, int, u32, int, int);
void fn_0004e738(int, int, void*, int);
int fn_0004fe94(int, int, int, float);
int fn_0005a600(int, int, int, int);
int fn_0005a71c(int, int, int, int, int);

struct unk_0070d5bc_a0 {
    char pad_0[356];
    u32 f_164;
    u32 f_168;
};
void fn_0070d5bc(unk_0070d5bc_a0* a0, int a1, int a2) {
    int t0;
    int t1;
    void* t3;
    int t6;
    void* t8;
    int v0;
    t0 = fn_0005a600((int)(a2), (int)(a1), (int)(100), (int)(350));
    a0->f_164 = (u32)(t0);
    t1 = fn_0005a71c((int)(a2), (int)(a1), (int)(1135), (int)(10), (int)(350));
    a0->f_168 = (u32)(t1);
    fn_0004dfc8((int)(a2), (int)(a1), (int)(1128), (int)(1), (int)(1));
    t3 = fn_00048e64((int)(a2), (int)(102), (int)(350));
    fn_0004dfc8((int)(a2), (int)(a1), (int)(t3), (int)(1), (int)(1));
    fn_0004dfc8((int)(a2), (int)(a1), (int)(a0->f_164), (int)(1), (int)(0));
    t6 = fn_0004fe94((int)(a2), (int)(a1), (int)(1128), (float)(0.0f));
    for (v0 = 0; v0 < 10; v0++) {
        fn_0004e738((int)(a2), (int)(a1), (void*)((char*)a0->f_168 + (int)(v0) * 1), (int)((int)(short)((u32)((int)(v0) * 1) << 5)));
        t8 = fn_00048e64((int)(a2), (int)(1136), (int)(350));
        fn_0004dfc8((int)(a2), (int)(a1), (int)((char*)t8 + (int)(v0) * 1), (int)(1), (int)(0));
    }
    fn_0004dfc8((int)(a2), (int)(a1), (int)(1135), (int)(1), (int)(0));
}

}
