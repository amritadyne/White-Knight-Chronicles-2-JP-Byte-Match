#include "wkc2.h"
extern "C" { void* fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); void* fn_00bc2f10(void*, const void*, int) __attribute__((nothrow)); } extern const char g_00880e88_1[]; struct Cb { char n[31]; u8 z; Cb() {} void nm(const char* s) { fn_00bc8af0(n, s, 32); z = 0; } virtual ~Cb() {} virtual void k(); };
struct D_00880e88 : Cb { char q[148]; u32 b0 : 1, b1 : 1, b2 : 1, b3 : 29; u32 zz; u16 a; u16 y; float b; D_00880e88(); virtual void k(); };
D_00880e88::D_00880e88() { nm(g_00880e88_1); b0 = 0; b2 = 0; b = 0; a = 0; }
