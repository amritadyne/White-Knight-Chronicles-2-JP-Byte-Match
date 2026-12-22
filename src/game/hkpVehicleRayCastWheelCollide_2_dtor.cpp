// By hand: destructors D2 fn_00f5b678, D1 fn_00f5b844, D0 fn_00f5b8f0 (D0 at 82%: register and scheduling choices after the member destructor). See HANDOFF, destructors with a conditional body.
#include "wkc2.h"
extern "C" { void fn_00f47128(void*) throw(); void fn_01057224(void*) throw(); void fn_01057384(void*, void*) throw(); void fn_01057194(u32, void*, int, int) throw(); }
struct hd_00f5b678_tm { u32 f_0; };
extern "C" { __thread hd_00f5b678_tm tls_00f5b8f0_0; }
struct hd_00f5b678_ref { u32 f_0; u16 f_4; };
struct stub_hd_00f5b678_arr { u32 a; u32 b; ~stub_hd_00f5b678_arr() { fn_00f47128(this); } };
struct stub_hd_00f5b678_r { virtual ~stub_hd_00f5b678_r() {} u16 f_4; u16 f_6; }; struct stub_hd_00f5b678_h : stub_hd_00f5b678_r { }; struct stub_hd_00f5b678_m : stub_hd_00f5b678_h { virtual ~stub_hd_00f5b678_m() {} };
struct hd_00f5b678 : stub_hd_00f5b678_m {
    static void operator delete(void* p, unsigned int) { fn_01057194(tls_00f5b8f0_0.f_0, p, FIELD(u16, p, 4), 11); }
    u32 f_8; u32 f_c; hd_00f5b678_ref* f_10; stub_hd_00f5b678_arr m_14; u8 f_1c;
    virtual ~hd_00f5b678();
};
hd_00f5b678::~hd_00f5b678() { if (f_10) { if (f_4 && f_10->f_4) fn_01057384(f_10, &f_1c); fn_01057224(f_10); } }
