#include "wkc2.h"
extern "C" { void* fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); void* fn_00bc2f10(void*, const void*, int) __attribute__((nothrow)); } extern const char g_00678df8_0[]; struct Cb { char n[31]; u8 z; Cb() {} void nm(const char* s) { fn_00bc2f10(n, s, 32); z = 0; } virtual ~Cb() {} virtual void k(); };
struct S : Cb { char q[452]; u16 a, b; char r[20]; u64 x : 32, y : 1, z : 1, w : 1, v : 29; int in(); }; int S::in() { nm(g_00678df8_0); y = 0; w = 0; a = 0; b = 0; return 1; }
