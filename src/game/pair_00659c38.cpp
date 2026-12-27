#include "wkc2.h"
extern "C" { void* fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); void* fn_00bc2f10(void*, const void*, int) __attribute__((nothrow)); } extern const char g_00659c38_0[]; struct Cb { char n[31]; u8 z; Cb() {} void nm(const char* s) { fn_00bc2f10(n, s, 32); z = 0; } virtual ~Cb() {} virtual void k(); };
extern "C" struct S : Cb { char p[268]; u64 a : 49, b : 1, c : 14; char q[512]; int e; }; extern "C" int fn_00659c38(S* s) { s->nm(g_00659c38_0); s->b = 0; s->e = 0; return 1; }
