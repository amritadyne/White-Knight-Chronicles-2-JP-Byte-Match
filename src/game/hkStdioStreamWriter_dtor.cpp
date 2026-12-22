// By hand: destructors of a stdio stream writer: D2 fn_00ca95dc, D0 fn_00ca953c (close the file if owned, then the base destructors; see HANDOFF).
#include "wkc2.h"
extern "C" { int fn_00bcc100(void*) throw(); void fn_00c8f930(u32, void*, int, int) throw(); }
struct hd_00ca95dc_tm { u32 f_0; };
extern "C" __thread hd_00ca95dc_tm tls_00ca953c_0;
struct stub_hd_00ca95dc_r { virtual ~stub_hd_00ca95dc_r() {} u16 f_4; u16 f_6; }; struct stub_hd_00ca95dc_h : stub_hd_00ca95dc_r { }; struct stub_hd_00ca95dc_m : stub_hd_00ca95dc_h { virtual ~stub_hd_00ca95dc_m() {} };
struct hd_00ca95dc : stub_hd_00ca95dc_m {
    static void operator delete(void* p, unsigned int) { fn_00c8f930(tls_00ca953c_0.f_0, p, FIELD(u16, p, 4), 27); }
    void* f_8; u8 f_c;
    virtual ~hd_00ca95dc();
};
hd_00ca95dc::~hd_00ca95dc() { if (f_8 && f_c) fn_00bcc100(f_8); f_8 = 0; }
