// flags -O2
#include "wkc2.h"

extern "C" {

void* fn_00041bd0(void*);
int fn_000769b4_2(void*, void*, int, int, int, int);
void* fn_000769b4(void*, void*, int, int, int, int);
bool fn_00076ee8(void*, void*);
int fn_00c097ec(u32, u16, void*);

struct unk_0023008c_l;
struct unk_0023008c_gm4410;
struct unk_0023008c_l {
    u32 f_0;
};
struct unk_0023008c_gm4410 {
    char pad_0[392];
    u8 f_188;
    char pad_189[799];
    u32 f_4a8;
};
struct unk_0023008c_a0 {
    char pad_0[8];
    u8 f_8;
};
extern char g_0023008c_0[];
extern unk_0023008c_gm4410 g_0023008c_1;
int fn_0023008c(unk_0023008c_a0* a0, int a1) {
    void* t0;
    void* t1;
    void* t2;
    int t3;
    int t4;
    unk_0023008c_l l;
    if ((int)(a1) != (int)(2)) {
        return (int)(1);
    }
    t0 = fn_00041bd0((void*)(a0));
    t1 = fn_00041bd0((void*)((&a0->f_8)));
    t2 = fn_000769b4((void*)(g_0023008c_0), (void*)(t0), (int)(0), (int)(-1), (int)(0), (int)(0));
    t3 = fn_00076ee8((void*)((&(&g_0023008c_1)->f_188)), (void*)(t2));
    if ((int)((u32)(t3) & 0xffff) == (int)(0)) {
        return (int)(0);
    }
    t4 = fn_000769b4_2((void*)(g_0023008c_0), (void*)(t1), (int)(0), (int)(-1), (int)(0), (int)(0));
    l.f_0 = (u32)(t4);
    fn_00c097ec((u32)((&g_0023008c_1)->f_4a8), (u16)((u16)((u32)(t3) & 0xffff)), (void*)((&l)));
    return (int)(0);
}

}
