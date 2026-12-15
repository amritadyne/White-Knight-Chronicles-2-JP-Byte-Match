#include "wkc2.h"

extern "C" {

int fn_000c3e50(u32, int, int);
int fn_000c3fb0(u32);
static void __attribute__((noinline)) stub_00164b4c(void* p0) { __asm__ volatile ("" : : "r"(p0)); }
int fn_001abe40(void);
int fn_001ac1a0(void);

struct unk_001669f8_a0 {
    char pad_0[4248];
    u32 f_1098;
};
struct unk_001669f8_vc0 {
    virtual void vf0();
    virtual void vf1();
    virtual void vf2();
    virtual void vf3();
    virtual void vf4();
    virtual void vf5();
    virtual void vf6();
    virtual void vf7();
    virtual void vf8();
    virtual void vf9();
    virtual void vf10(void);
};
extern char g_001669f8_0[];
void fn_001669f8(unk_001669f8_a0* a0) {
    int t7;
    int t8;
    int t10;
    u32 v0;
    u32 v1;
    u32 v7;
    stub_00164b4c((void*)(a0));
    v0 = (u32)(FIELD(u32, FIELD(u32, g_001669f8_0, 0), 84));
    fn_000c3e50((u32)(v0), (int)(1), (int)(1));
    fn_000c3e50((u32)(v0), (int)(23), (int)(516));
    fn_000c3e50((u32)(v0), (int)(24), (int)(0));
    fn_000c3e50((u32)(v0), (int)(9), (int)(1));
    fn_000c3e50((u32)(v0), (int)(2), (int)(1));
    fn_000c3e50((u32)(v0), (int)(13), (int)(1));
    t7 = fn_000c3fb0((u32)(v0));
    if ((int)(a0->f_1098) != (int)(0)) {
        v1 = (u32)(a0->f_1098);
        t8 = fn_001abe40();
        v7 = (u32)(v1);
        for (;;) {
            if ((int)((int)(signed char)(FIELD(u8, v7, 42))) > (int)(99)) {
                break;
            }
            ((unk_001669f8_vc0*)(FIELD(u32, v7, 0)))->vf10();
            v7 = (u32)(FIELD(u32, v7, 8));
            if ((int)(v7) == (int)(0)) {
                break;
            }
        }
        t10 = fn_001ac1a0();
    }
}

}
