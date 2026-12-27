// flags -O2
#include "wkc2.h"

extern "C" {

bool fn_000f9878(u32);
void fn_006ab808(u32);
static void __attribute__((noinline)) stub_007bfed4(void* p0, void* p1, int p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }

struct unk_007c0684_g6cd8;
struct unk_007c0684_g6cd8_0;
struct unk_007c0684_g6cd8 {
    unk_007c0684_g6cd8_0* f_0;
};
struct unk_007c0684_g6cd8_0 {
    char pad_0[128];
    u32 f_80;
};
struct unk_007c0684_a0 {
    char pad_0[36];
    u32 f_24;
    char pad_28[14];
    u16 f_36;
    char pad_38[108];
    u32 f_a4;
    char pad_a8[144];
    u8 f_138;
    char pad_139[7];
    u16 f_140;
    char pad_142[6];
    u8 f_148;
    u8 f_149;
};
extern unk_007c0684_g6cd8 g_007c0684_0;
void fn_007c0684(unk_007c0684_a0* a0, void* a1) {
    int t2;
    int t7;
    int t12;
    if ((int)(a0->f_148) == (int)(0)) {
        if ((int)(a0->f_140) != (int)(1000)) {
            fn_006ab808((u32)(a0->f_24));
            a0->f_148 = (u8)(1);
            if ((int)(a0->f_140) != (int)(480)) {
                if ((int)(a0->f_138) == (int)(0)) {
                    stub_007bfed4((void*)(a0), (void*)(a1), (int)((int)(short)(a0->f_36)));
                    if ((int)(a0->f_149) != (int)(0)) {
                        a0->f_a4 = (u32)((u32)(a0->f_a4) | 0x20);
                    }
                    return;
                }
                t2 = fn_000f9878((u32)((&g_007c0684_0)->f_0->f_80));
                if ((int)((u32)(t2) & 0xff) != (int)(0)) {
                    stub_007bfed4((void*)(a0), (void*)(a1), (int)((int)(short)(a0->f_36)));
                    if ((int)(a0->f_149) != (int)(0)) {
                        a0->f_a4 = (u32)((u32)(a0->f_a4) | 0x20);
                    }
                    return;
                }
                a0->f_138 = (u8)((u32)(t2) & 0xff);
                fn_006ab808((u32)(a0->f_24));
                stub_007bfed4((void*)(a0), (void*)(a1), (int)((int)(short)(a0->f_36)));
                if ((int)(a0->f_149) != (int)(0)) {
                    a0->f_a4 = (u32)((u32)(a0->f_a4) | 0x20);
                }
                return;
            }
            a0->f_149 = (u8)(1);
            if ((int)(a0->f_138) == (int)(0)) {
                stub_007bfed4((void*)(a0), (void*)(a1), (int)((int)(short)(a0->f_36)));
                if ((int)(a0->f_149) != (int)(0)) {
                    a0->f_a4 = (u32)((u32)(a0->f_a4) | 0x20);
                }
                return;
            }
            t7 = fn_000f9878((u32)((&g_007c0684_0)->f_0->f_80));
            if ((int)((u32)(t7) & 0xff) != (int)(0)) {
                stub_007bfed4((void*)(a0), (void*)(a1), (int)((int)(short)(a0->f_36)));
                if ((int)(a0->f_149) != (int)(0)) {
                    a0->f_a4 = (u32)((u32)(a0->f_a4) | 0x20);
                }
                return;
            }
            a0->f_138 = (u8)((u32)(t7) & 0xff);
            fn_006ab808((u32)(a0->f_24));
            stub_007bfed4((void*)(a0), (void*)(a1), (int)((int)(short)(a0->f_36)));
            if ((int)(a0->f_149) != (int)(0)) {
                a0->f_a4 = (u32)((u32)(a0->f_a4) | 0x20);
            }
            return;
        }
    }
    if ((int)(a0->f_138) == (int)(0)) {
        stub_007bfed4((void*)(a0), (void*)(a1), (int)((int)(short)(a0->f_36)));
        if ((int)(a0->f_149) != (int)(0)) {
            a0->f_a4 = (u32)((u32)(a0->f_a4) | 0x20);
        }
        return;
    }
    t12 = fn_000f9878((u32)((&g_007c0684_0)->f_0->f_80));
    if ((int)((u32)(t12) & 0xff) != (int)(0)) {
        stub_007bfed4((void*)(a0), (void*)(a1), (int)((int)(short)(a0->f_36)));
        if ((int)(a0->f_149) != (int)(0)) {
            a0->f_a4 = (u32)((u32)(a0->f_a4) | 0x20);
        }
        return;
    }
    a0->f_138 = (u8)((u32)(t12) & 0xff);
    fn_006ab808((u32)(a0->f_24));
    stub_007bfed4((void*)(a0), (void*)(a1), (int)((int)(short)(a0->f_36)));
    if ((int)(a0->f_149) != (int)(0)) {
        a0->f_a4 = (u32)((u32)(a0->f_a4) | 0x20);
    }
}

}
