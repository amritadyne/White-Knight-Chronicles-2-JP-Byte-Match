#include "wkc2.h"

extern "C" {

static int __attribute__((noinline)) stub_00559934(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
int fn_005604ec(void*, u16, void*);
void* fn_00562e6c(u32, int);
u32 fn_005a00f8(void*, void*);
void fn_00bc2f30(void*, int, int);

struct unk_0055a6a4_g1660;
struct unk_0055a6a4_g1660 {
    char pad_0[4];
    u8 f_4;
};
struct unk_0055a6a4_a0 {
    u32 f_0;
};
extern char g_0055a6a4_0[];
u32 fn_0055a6a4(unk_0055a6a4_a0* a0, void* a1) {
    void* t0;
    int t2;
    int t3;
    u32 t4;
    void* v11;
    u32 v12;
    u32 v13;
    u32 v18;
    t0 = fn_00562e6c((u32)(a0->f_0), (int)(0));
    fn_00bc2f30((void*)((g_0055a6a4_0 + 4)), (int)(0), (int)(768));
    t2 = stub_00559934((void*)(a0));
    t3 = fn_005604ec((void*)(t0), (u16)((u16)t2), (void*)((g_0055a6a4_0 + 4)));
    v11 = (void*)((g_0055a6a4_0 + 4));
    v13 = (u32)(0);
    for (v12 = 0; (u32)(v12) < (u32)((int)(t3)); v12++) {
        t4 = fn_005a00f8((void*)(v11), (void*)(a1));
        v11 = (void*)((char*)v11 + 4);
        v13 = (u32)(v13 + t4);
    }
    v18 = (u32)(v13);
    return (u32)(v18);
}

}
