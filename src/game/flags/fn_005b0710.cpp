#include "wkc2.h"

extern "C" {

int fn_00bc2fc0(void*, void*);

struct unk_005b0710_g1a14;
struct unk_005b0710_g1a14 {
    u32 f_0;
};
struct unk_005b0710_a0 {
    u8 f_0;
};
extern unk_005b0710_g1a14 g_005b0710_0;
extern char g_005b0710_1[];
void* fn_005b0710(unk_005b0710_a0* a0) {
    int t0;
    u32 v1;
    int v11;
    void* v12;
    if ((int)(a0) != (int)(0)) {
        if ((int)(a0->f_0) != (int)(0)) {
            if ((int)((&g_005b0710_0)->f_0) != (int)(0)) {
                v1 = (u32)((&g_005b0710_0)->f_0);
                v11 = (int)(0);
                v12 = (void*)(g_005b0710_1);
                while ((t0 = fn_00bc2fc0((void*)(v1), (void*)(a0)), (int)(t0) != (int)(0))) {
                    if ((int)(FIELD(u32, v12, 0)) == (int)(0)) {
                        return (void*)(0);
                    }
                    v1 = (u32)(FIELD(u32, v12, 0));
                    v11 = (int)(v11 + 1);
                    v12 = (void*)((char*)v12 + 4);
                }
                return (void*)(v11);
            }
        }
    }
    return (void*)(0);
}

}
