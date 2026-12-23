extern "C" void stub_any();
#include "wkc2_ref.h"

struct OB_0034c47c { virtual ~OB_0034c47c() {} };
struct O_0034c47c : OB_0034c47c { O_0034c47c(int) __asm__("fn_002cec28"); virtual ~O_0034c47c() {} char p[12]; };
extern "C" { void* fn_002aeebc(void*); float fn_0003fa18(void*); void fn_002c1edc(void*, void*, O_0034c47c*); u8 fn_002cec88(O_0034c47c*); int fn_002cec80(O_0034c47c*); void fn_002c0298(void*, u16, int); }
struct Gt_0034c47c { char p[8]; void* q; };
extern Gt_0034c47c* G_t;
struct A8_0034c47c { int a, b; };
struct V3_0034c47c { float x, y, z; V3_0034c47c(float a, float b, float c) { float* t = (float*)(u32)this; t[0] = a; t[1] = b; t[2] = c; } } __attribute__((aligned(16)));
extern "C" int fn_0034c47c(A8_0034c47c* p) { void* t = fn_002aeebc(G_t->q); float x = fn_0003fa18(p++); float y = fn_0003fa18(p++); float z = fn_0003fa18(p); O_0034c47c o(0); V3_0034c47c v(x, y, z); fn_002c1edc(t, &v, &o); if (fn_002cec88(&o)) { fn_002c0298(t, fn_002cec80(&o), 0); } return 1; }
// as .fn_0034c47c 0034c47c
