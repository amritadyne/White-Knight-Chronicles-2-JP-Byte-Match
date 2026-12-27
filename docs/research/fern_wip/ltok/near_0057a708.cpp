// flags -O2
#include "wkc2.h"

extern "C" {

int fn_000769b4(void*, void*, int, int, int, int);
static void __attribute__((noinline)) stub_0057a40c(void* p0, int p1, int p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }
int fn_005afc08(void*);
void* fn_005b00e0(void*);
u32 fn_005b0234(void*);
void fn_00bc2f30(void*, int, int);

struct unk_0057a708_a0 {
    u32 f_0;
    void* f_4;
    char pad_8[128];
    u8 f_88;
};
extern char g_0057a708_0[];
void fn_0057a708(unk_0057a708_a0* a0, void* a1) {
    void* t1;
    int t2;
    int t3;
    int t4;
    int v11;
    void* v12;
    int v13;
    fn_00bc2f30((void*)(a0), (int)(0), (int)(328));
    if ((int)(a1) != (int)(0)) {
        t1 = fn_005b00e0((void*)(a1));
        t2 = fn_000769b4((void*)(g_0057a708_0), (void*)(t1), (int)(0), (int)(-1), (int)(0), (int)(0));
        a0->f_4 = (void*)(a1);
        a0->f_0 = (u32)(t2);
        t3 = fn_005b0234((void*)(a1));
        v11 = (int)(0);
        v12 = (void*)((&a0->f_88));
        v13 = (int)(t3);
        while ((t4 = fn_005afc08((void*)(a1)), (u32)(v11) < (u32)(t4))) {
            FIELD(float, v12, 0) = (float)(int)(FIELD(u16, v13, 8));
            v11 = (int)(v11 + 1);
            v12 = (void*)((char*)v12 + 12);
            v13 = (int)((char*)v13 + 20);
        }
        stub_0057a40c((void*)(a0), (int)(0), (int)(0));
        return;
    }
}

}
