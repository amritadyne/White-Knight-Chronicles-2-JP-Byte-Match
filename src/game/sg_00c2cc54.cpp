
#include "wkc2.h"
#include "wkc2_ref.h"
extern "C" { void _ZdlPv(void*); void fn_00035ad4(u32); void fn_0052f048(void*); }
struct Mb_00c2cc54_00c2cc54 : Ref<1> { void cl() { fn_0052f048(this); } };
struct Bs_00c2cc54_00c2cc54 { virtual ~Bs_00c2cc54_00c2cc54() __asm__("fn_005195c8"); char q[60]; };
struct slot_00c2cc54_00c2cc54 : Bs_00c2cc54_00c2cc54 { Mb_00c2cc54_00c2cc54 r; char z[60]; int h; void close() { if (h != -1) { fn_00035ad4(h); h = -1; } } void cl2() { close(); fn_0052f048(&r); } virtual ~slot_00c2cc54_00c2cc54(); };
slot_00c2cc54_00c2cc54::~slot_00c2cc54_00c2cc54() { if (h != -1) { fn_00035ad4(h); h = -1; } fn_0052f048(&r); }
// as ._ZN22slot_00c2cc54_00c2cc54D0Ev 00c2cc54
