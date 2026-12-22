#include "wkc2.h"
#include "wkc2_hktimer.h"

extern "C" {

int fn_00e3b6d8(void*, void*, int);

struct unk_00e51ae8_l;
struct unk_00e51ae8_a0_30;
struct unk_00e51ae8_l {
    char pad_0[4];
    u32 f_4;
};
struct unk_00e51ae8_a0_30 {
    char pad_0[28];
    u32 f_1c;
};
struct unk_00e51ae8_a0 {
    char pad_0[12];
    u32 f_c;
    char pad_10[32];
    unk_00e51ae8_a0_30* f_30;
};
struct unk_00e51ae8_a1 {
    virtual void vf0();
    virtual void vf1();
    virtual void vf2();
    virtual void vf3();
    virtual void vf4();
    virtual void vf5();
    virtual void vf6();
    virtual void vf7(void);
};
struct unk_00e51ae8_vc1 {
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
    virtual int vf10(int, void*);
};
extern char g_00e51ae8_0[];
extern char g_00e51ae8_1[];
extern __thread hk_mon_stream* tls_00e51ae8_0;
struct cm_pair { u32 a; u32 b; };
struct cm_30 { char pad_0[28]; cm_pair* m_pairs; };
void fn_00e51ae8(unk_00e51ae8_a0* a0, unk_00e51ae8_a1* a1) {
    a1->vf7();
    HK_TIMER(*tls_00e51ae8_0, g_00e51ae8_0, 12);
    fn_00e3b6d8((void*)(a0), (void*)(a1), (int)(27));
    cm_pair* p = ((cm_30*)a0->f_30)->m_pairs;
    if (p) {
        unk_00e51ae8_l l;
        ((unk_00e51ae8_vc1*)(a0->f_c))->vf10((int)(1), (void*)((&l)));
        for (int i = 0; i < (int)l.f_4; i++) {
            p[i].a = 0;
            p[i].b = 0;
        }
    }
    HK_TIMER(*tls_00e51ae8_0, g_00e51ae8_1, 12);
}
}
