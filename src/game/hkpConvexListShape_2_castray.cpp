#include "wkc2.h"
#include "wkc2_hktimer.h"

extern "C" {


struct unk_00de5930_l;
struct unk_00de5930_l {
    void* f_0;
    void* f_4;
    u32 f_8;
    void* f_c;
    char pad_end[264];
};
struct unk_00de5930_a0 {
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
    virtual void vf10();
    virtual void vf11();
    virtual void vf12();
    virtual void vf13();
    virtual void vf14();
    virtual void vf15();
    virtual void vf16();
    virtual void vf17();
    virtual void vf18();
    virtual void vf19();
    virtual int vf20(void);
    virtual int vf21(void*);
    virtual void vf22();
    virtual void* vf23(void*, void*);
};
struct unk_00de5930_a2 {
    char pad_0[8];
    u32 f_8;
};
struct unk_00de5930_vc1 {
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
    virtual void vf10(void*, void*, void*);
};
extern char g_00de5930_0[];
extern char g_00de5930_1[];
extern __thread hk_mon_stream* tls_00de5930_0;
struct sc_in { void* m_shape; int m_key; u32 m_f8; void* m_parent; };
struct sc_buf { char b[256]; };
void fn_00de5930(unk_00de5930_a0* a0, void* a1, unk_00de5930_a2* a2, void* a3) {
    HK_TIMER(*tls_00de5930_0, g_00de5930_0, 12);
    sc_buf buffer;
    for (int key = a0->vf20(); key != -1; key = a0->vf21((void*)key)) {
        sc_in in;
        void* child = a0->vf23((void*)key, &buffer);
        in.m_key = key;
        in.m_shape = child;
        in.m_f8 = a2->f_8;
        in.m_parent = a2;
        ((unk_00de5930_vc1*)child)->vf10(a1, &in, a3);
    }
    HK_TIMER(*tls_00de5930_0, g_00de5930_1, 12);
}
}
