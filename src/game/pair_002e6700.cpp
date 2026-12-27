#include "wkc2.h"

extern "C" {

int fn_0014422c(void*);
static void* __attribute__((noinline)) stub_002e4124(void) { void* r; __asm__ volatile ("" : "=r"(r)); return r; }
int fn_00320950(void*);
u32 fn_0032313c(void*, int, u8);
int fn_00323204(void*, int, u8);
int fn_0032336c(void*, int, u8);
int fn_003234d4(void*, int, u8);
int fn_003236e0(void*, int, u8);
int fn_00323b2c(void*, int, u8);
int fn_00324258(void*, int, u8);
int fn_00324690(void*, int, u8);
int fn_00325504(void*, int, u8, u8);

struct unk_002e6700_gm23bc;
struct unk_002e6700_gm23bc_0;
struct unk_002e6700_gm23bc {
    unk_002e6700_gm23bc_0* f_0;
};
struct unk_002e6700_gm23bc_0 {
    char pad_0[128];
    u32 f_80;
};
extern unk_002e6700_gm23bc g_002e6700_0;
int fn_002e6700(int a0, void* a1, int a2, int a3, int a4) {
    void* t0;
    int t1;
    int t5;
    int t2;
    int t3;
    int t4;
    int t6;
    int t7;
    int t8;
    int t10;
    int t9;
    int t11;
    int v9;
    t0 = stub_002e4124();
    if ((int)((u32)(a1) & 0x1) != (0)) {
        t1 = fn_00324690((void*)(t0), (int)(0), (u8)((u8)a3));
    }
    if ((int)((u32)(a1) & 0x2) != (int)(0)) {
        t2 = fn_003236e0((void*)(t0), (int)(0), (u8)((u8)a3));
    }
    if ((int)((u32)(a1) & 0x4) != (int)(0)) {
        t3 = fn_00325504((void*)(t0), (int)(0), (u8)((u8)a3), (u8)((u8)a4));
    }
    if ((int)((u32)(a1) & 0x100) != (int)(0)) {
        t4 = fn_00323b2c((void*)(t0), (int)(0), (u8)((u8)a3));
    }
    if ((int)((u32)(a1) & 0x8) != (int)(0)) {
        __typeof__((int)(0)) r_0 = (int)(0);
        t5 = fn_003234d4((void*)(t0), r_0, (u8)((u8)a3));
    }
    if ((int)((u32)(a1) & 0x10) != (int)(0)) {
        t6 = fn_0032336c((void*)(t0), (int)(0), (u8)((u8)a3));
    }
    if ((int)((u32)(a1) & 0x80) != (int)(0)) {
        t7 = fn_00324258((void*)(t0), (int)(0), (u8)((u8)a3));
    }
    if ((int)((u32)(a1) & 0x20) != (int)(0)) {
        t8 = fn_00323204((void*)(t0), (int)(0), (u8)((u8)a3));
    }
    if ((int)((u32)(a1) & 0x40) != (int)(0)) {
        t9 = fn_0032313c((void*)(t0), (int)(0), (u8)((u8)a3));
    }
    if ((int)(a2) != (int)(0)) {
        if (*(void**)&(FIELD(u32, (u32)((&g_002e6700_0)->f_0->f_80) + 851968, 4044)) != 0) {
            v9 = (int)(FIELD(u32, (int)((&g_002e6700_0)->f_0->f_80) + 851968, 4044) + 21216);
        } else {
            v9 = (int)(0);
        }
        t10 = fn_00320950((void*)(t0));
        if ((int)((u32)(t10) & 0xff) != (int)(0)) {
            if ((int)((u32)(FIELD(u32, v9, 2012)) & 0x2) != (int)(0)) {
                t11 = fn_0014422c((void*)(a1));
            }
        }
    }
    return (int)(1);}

}
