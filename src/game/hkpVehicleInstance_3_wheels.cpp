#include "wkc2.h"
#include "wkc2_hktimer.h"

extern "C" {

void fn_010571d4(void*, void*, void*);
void fn_010571f4(void*, void*, void*);

struct unk_00f48a78_l;
struct unk_00f48a78_a0_1c;
struct unk_00f48a78_a0_34;
struct unk_00f48a78_l {
    union { float v_float; vec v_vec; } f_0;
};
struct unk_00f48a78_a0_1c {
    char pad_0[32];
    u8 f_20;
    char pad_21[107];
    u32 f_8c;
};
struct unk_00f48a78_a0_34 {
    char pad_0[8];
    u32 f_8;
};
struct unk_00f48a78_a0 {
    char pad_0[24];
    u32 f_18;
    unk_00f48a78_a0_1c* f_1c;
    char pad_20[20];
    unk_00f48a78_a0_34* f_34;
    char pad_38[4];
    u32 f_3c;
    char pad_40[8];
    u32 f_48;
};
struct unk_00f48a78_vc0 {
    virtual void vf0();
    virtual void vf1();
    virtual void vf2();
    virtual void vf3();
    virtual void vf4();
    virtual void vf5();
    virtual void vf6();
    virtual void vf7(void*);
};
extern char g_00f48a78_0[];
extern char g_00f48a78_1[];
extern __thread hk_mon_stream* tls_00f48a78_0;
struct vw_tr { vec r[4]; };
struct vw_wheel { char pad_0[80]; vec m_hardPointWs; vec m_contactPointWs; vec pad_70; vec m_spinAxisWs; char pad_90[80]; };
struct vw_par { vec m_hardPointCs; vec m_directionCs; float m_length; char pad_24[12]; };
struct vw_wp { float m_radius; char pad_4[36]; };
struct vw_data { char pad_0[32]; signed char m_numWheels; char pad_21[107]; vw_wp* m_wheelParams; };
struct vw_susp { char pad_0[8]; vw_par* m_wheelParams; };
struct vw_inst { char pad_0[24]; char* m_chassis; vw_data* m_data; char pad_20[20]; vw_susp* m_suspension; char pad_38[4]; unk_00f48a78_vc0* m_wheelCollide; char pad_40[8]; vw_wheel* m_wheelsInfo;
  void update(); };
void fn_00f48a78(vw_inst* a0) {
    HK_TIMER(*tls_00f48a78_0, g_00f48a78_0, 12);
    const vw_tr& t = *(const vw_tr*)(a0->m_chassis + 240);
    for (int i = 0; i < a0->m_data->m_numWheels; i++) {
        vw_wheel& w = a0->m_wheelsInfo[i];
        vec& spin = w.m_spinAxisWs;
        vec& hp = w.m_hardPointWs;
        fn_010571d4(&spin, (void*)&t, (void*)&a0->m_suspension->m_wheelParams[i].m_directionCs);
        fn_010571f4(&hp, (void*)&t, (void*)&a0->m_suspension->m_wheelParams[i].m_hardPointCs);
        unk_00f48a78_l l;
        l.f_0.v_float = a0->m_suspension->m_wheelParams[i].m_length + a0->m_data->m_wheelParams[i].m_radius;
        w.m_contactPointWs = vec_madd(spin, vec_splat(l.f_0.v_vec, 0), hp);
    }
    a0->m_wheelCollide->vf7((void*)(a0));
    HK_TIMER(*tls_00f48a78_0, g_00f48a78_1, 12);
}
}
