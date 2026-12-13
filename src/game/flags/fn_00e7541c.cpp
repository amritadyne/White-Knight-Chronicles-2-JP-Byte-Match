#include "wkc2.h"

extern "C" {

void fn_00e7a508(void*, void*, void*);

struct unk_00e7541c_a3 {
    virtual void vf0();
    virtual void vf1();
    virtual void vf2();
    virtual void vf3();
    virtual void vf4();
    virtual void vf5();
    virtual void vf6();
    virtual void vf7(void*);
    virtual void vf8(void);
};
extern char g_00e7541c_0[];
void fn_00e7541c(int a0, void* a1, void* a2, unk_00e7541c_a3* a3) {
    a3->vf7((void*)(g_00e7541c_0));
    fn_00e7a508((void*)(a1), (void*)(a2), (void*)(a3));
    a3->vf8();
}

}
