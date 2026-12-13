#include "wkc2.h"

extern "C" {

void fn_0002a5d4(u32, void*);
int fn_002cd048(void*);
void* fn_002cd050(void*);
int fn_002d93d8(void*);

struct unk_002df518_gm24b8;
struct unk_002df518_gm24b8_0;
struct unk_002df518_gm24b8 {
    unk_002df518_gm24b8_0* f_0;
};
struct unk_002df518_gm24b8_0 {
    char pad_0[148];
    u32 f_94;
};
extern unk_002df518_gm24b8 g_002df518_0;
void fn_002df518(int a0, void* a1) {
    void* t0;
    int t1;
    int t2;
    int v11;
    int v12;
    if ((int)((&g_002df518_0)->f_0->f_94) != (int)(0)) {
        t0 = fn_002cd050((void*)(a1));
        t1 = fn_002d93d8((void*)(t0));
        if ((int)((u32)(t1) & 0xffff) != (int)(0)) {
            v11 = (int)(0);
            v12 = (int)(0);
            do {
                t2 = fn_002cd048((void*)(a1));
                fn_0002a5d4((u32)((&g_002df518_0)->f_0->f_94), (void*)((u32)((u32)(t2) << 16) | (u32)(v12)));
                v12 = (int)((u32)(v11 + 1) & 0xffff);
                v11 = (int)(v11 + 1);
            } while ((int)((u32)(t1) & 0xffff) != (int)(v12));
        }
    }
}

}
