// By hand: destructors of a Havok stream reader (D2 fn_00ca459c, D1
// fn_00ca4638, D0 fn_00ca46d4). Three base levels under the class: the
// root's vtable store goes through the zero-extended this. The deleting
// destructor frees through the thread's memory with the size at offset 4.
#include "wkc2.h"
extern "C" {
void fn_00c90708(u32, u32) throw();
void fn_00c8f930(u32, void*, u16, int) throw();
}
struct hs_00ca459c_tm { u32 f_0; };
extern "C" __thread hs_00ca459c_tm tls_00ca459c_0;
struct stub_00ca459c_r { virtual ~stub_00ca459c_r() {} u16 f_4; u16 f_6; };
struct stub_00ca459c_h : stub_00ca459c_r { };
struct stub_00ca459c_m : stub_00ca459c_h { virtual ~stub_00ca459c_m() {} };
struct hs_00ca459c : stub_00ca459c_m {
    static void operator delete(void* p, unsigned int) { fn_00c8f930(tls_00ca459c_0.f_0, p, ((stub_00ca459c_r*)p)->f_4, 27); }
    u32 f_8; u32 f_c; u32 f_10; u32 f_14; u32 f_18;
    virtual ~hs_00ca459c();
};
hs_00ca459c::~hs_00ca459c() { if (f_18 <= 1) fn_00c90708(tls_00ca459c_0.f_0, f_8); }
