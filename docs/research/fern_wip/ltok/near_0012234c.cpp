// flags -O2
#include "wkc2.h"

extern "C" {

int fn_000f6628(void*);
bool fn_000f73fc(void*, void*, int);
static void __attribute__((noinline)) stub_0011d428(void* p0, int p1, int p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }
void fn_00bc2ee0(void*, void*, int);

struct unk_0012234c_a0 {
    char pad_0[17244];
    u8 f_435c;
    char pad_435d[1];
    u16 f_435e;
    char pad_4360[12];
    u8 f_436c;
    char pad_436d[3];
    u8 f_4370;
    char pad_4371[3951];
    u8 f_52e0;
    char pad_52e1[21307];
    u32 f_a61c;
    char pad_a620[48];
    u8 f_a650;
};
int fn_0012234c(unk_0012234c_a0* a0) {
    int t2;
    int v1;
    if ((int)((int)(signed char)(a0->f_436c)) != (int)(1)) {
        if ((int)((int)(signed char)(a0->f_436c)) != (int)(0)) {
            return (int)(1);
        }
        a0->f_435c = (u8)((int)(signed char)(a0->f_436c));
        stub_0011d428((void*)(a0), (int)(0), (int)(4422));
        return (int)(0);
    }
    v1 = (int)((int)(signed char)(a0->f_436c));
    fn_000f6628((void*)((&a0->f_52e0)));
    t2 = fn_000f73fc((void*)((&a0->f_52e0)), (void*)((&a0->f_4370)), (int)((int)a0->f_a61c));
    if ((int)((u32)(t2) & 0xff) == (int)(0)) {
        if ((int)(((u32*)(&a0->f_52e0))[16]) != (int)(4321)) {
            a0->f_435c = (u8)((u32)(t2) & 0xff);
            return (int)(0);
        }
        a0->f_435c = (u8)(-2);
        return (int)(0);
    }
    fn_00bc2ee0((void*)((&a0->f_a650)), (void*)((&a0->f_4370)), (int)(156));
    a0->f_435e = (u16)(v1);
    return (int)(1);
}

}
