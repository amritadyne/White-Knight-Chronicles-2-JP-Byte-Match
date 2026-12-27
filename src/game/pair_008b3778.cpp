#include "wkc2.h"
extern "C" { void* fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); void* fn_00bc2f10(void*, const void*, int) __attribute__((nothrow)); } extern const char g_008b3778_0[]; struct Cb { char n[31]; u8 z; Cb() {} void nm(const char* s) { fn_00bc8af0(n, s, 32); z = 0; } virtual ~Cb() {} virtual void k(); };
struct S : Cb { char q[224]; int a; char r[328]; bool b; int in(); }; int S::in() { nm(g_008b3778_0); a = 0; b = 0; return 1; }
