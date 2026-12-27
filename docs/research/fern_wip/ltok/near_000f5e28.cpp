// flags -O2
#include "wkc2.h"

extern "C" {

int fn_00bc5190(void*);
void* fn_00bc51a0(void*);
int fn_0105af08(u32, int);
void fn_0105af28(u32);

struct unk_000f5e28_l;
struct unk_000f5e28_l {
    u32 f_0;
    u32 f_4;
};
struct unk_000f5e28_a0 {
    char pad_0[20924];
    u32 f_51bc;
};
struct unk_000f5e28_a1 {
    u32 f_0;
    char pad_4[20];
    u16 f_18;
};
int fn_000f5e28(unk_000f5e28_a0* a0, unk_000f5e28_a1* a1) {
    int t0;
    int t2;
    unk_000f5e28_l l;
    if ((u32)(a1) != (u32)(0)) {
        if ((int)((u32)(a1->f_18) & 0x20) == (int)(0)) {
            return (int)(0);
        }
        t0 = fn_0105af08((u32)(a0->f_51bc), (int)(0));
        if ((int)(t0) != (int)(0)) {
            return (int)(0);
        }
        fn_00bc5190((void*)((&l)));
        l.f_0 = (u32)(a1->f_0);
        l.f_4 = (u32)(t0);
        t2 = (int)fn_00bc51a0((void*)((&l)));
        if ((int)(t2) == (int)(0)) {
            a1->f_18 = (u16)((u32)((((u32)((((u32)(a1->f_18) << 26) | ((u32)(a1->f_18) >> 6)) & 0x7fffffff) << 6) | ((u32)((((u32)(a1->f_18) << 26) | ((u32)(a1->f_18) >> 6)) & 0x7fffffff) >> 26)) & 0xffffffff) | 0x40);
            fn_0105af28((u32)(a0->f_51bc));
            return (int)((int)((u32)(-__builtin_abs((int)(t2))) >> 31));
        } else {
            fn_0105af28((u32)(a0->f_51bc));
            return (int)((int)((u32)(-__builtin_abs((int)(t2))) >> 31));
        }
    }
    return (int)(0);
}

}
