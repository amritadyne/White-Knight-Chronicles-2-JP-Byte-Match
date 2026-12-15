#include "wkc2.h"

extern "C" {

void* fn_00a3edc8(void);
void fn_00a3f134(int, void*);

struct unk_00a52554_gm2684;
struct unk_00a52554_gm2684 {
    u32 f_0;
};
extern unk_00a52554_gm2684 g_00a52554_0;
void* fn_00a52554(void* a0) {
    void* t0;
    t0 = fn_00a3edc8();
    if ((int)(t0) == (int)(0)) {
        if ((int)((&g_00a52554_0)->f_0) != (int)(0)) {
            fn_00a3f134((int)(0), (void*)(a0));
            return (void*)(t0);
        }
        fn_00a3f134((int)(0), (void*)(0));
        return (void*)(t0);
    }
    return (void*)(t0);
}

}
