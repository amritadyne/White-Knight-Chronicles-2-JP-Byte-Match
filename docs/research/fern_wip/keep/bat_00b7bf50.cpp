#include "wkc2.h"
extern "C" void stub_any();
extern "C" { int fn_0105af08(void*, unsigned long long); int fn_0105af28(void*); void* fn_00c61740(void*, const char*); void* fn_00c6d290(void*, int); void* fn_00c6c998(void*, u32); void* fn_00c6b7a8(void*); }
extern char co[] __asm__("lbl_01552ac0");
struct Mg { char z[372]; char m[4]; }; Mg mg __asm__("lbl_01551208");
extern "C" { void* fn_00b89d40(void*, u32, u32); u32 fn_00b896ec(void*); }
static inline void lg(char* m, u8 s, u8 n) { fn_00c6b7a8(fn_00c61740(co, "[mx] (error) local memory allocation failure")); fn_00c6b7a8(fn_00c6c998(fn_00c61740(fn_00c61740(co, "\t"), "total size = "), fn_00b896ec(m))); fn_00c6b7a8(fn_00c6c998(fn_00c61740(fn_00c61740(co, "\t"), "req size = "), s)); fn_00c6b7a8(fn_00c6c998(fn_00c61740(fn_00c61740(co, "\t"), "req align = "), n));  }
void* f(u8 s, u8 n) { void* r = fn_00b89d40(mg.m, s, n); if (!r) lg(mg.m, s, n); return r; }
// as ._Z1fjj 00b7bf50
