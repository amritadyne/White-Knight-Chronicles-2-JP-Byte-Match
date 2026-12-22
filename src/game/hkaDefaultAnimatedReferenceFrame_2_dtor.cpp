// By hand: destructors D2 fn_00f96b70, D1 fn_00f96c1c, D0 fn_00f96cc8 (see HANDOFF, destructors with a conditional body).
#include "wkc2.h"
extern "C" { void fn_01057194(u32, void*, int, int) throw(); }
struct hd_00f96b70_tm { u32 f_0; };
extern "C" __thread hd_00f96b70_tm tls_00f96b70_0;
struct stub_hd_00f96b70_r { virtual ~stub_hd_00f96b70_r() {} u16 f_4; u16 f_6; }; struct stub_hd_00f96b70_h : stub_hd_00f96b70_r { }; struct stub_hd_00f96b70_m : stub_hd_00f96b70_h { virtual ~stub_hd_00f96b70_m() {} };
struct hd_00f96b70 : stub_hd_00f96b70_m {
    static void operator delete(void* p, unsigned int) { fn_01057194(tls_00f96b70_0.f_0, p, ((stub_hd_00f96b70_r*)p)->f_4, 58); }
    char pad_8[44]; void* f_34; u32 f_38;
    virtual ~hd_00f96b70();
};
hd_00f96b70::~hd_00f96b70() { if (f_4) fn_01057194(tls_00f96b70_0.f_0, f_34, f_38 << 4, 58); }
