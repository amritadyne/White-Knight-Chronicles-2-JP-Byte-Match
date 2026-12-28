#include "wkc2.h"
extern "C" struct A { u32 a, b, c; u8 d; char p[3]; u32 e; u8 f; }; extern "C" { int fn_00bc5730(int*, int, int, int, int, int, A*); int fn_000f3818(int); int fn_000f382c(int); void fn_00546f10() { A a; int x; __builtin_memset(&a, 0, sizeof(a)); a.a = 200; a.d = 16; a.b = 1; a.f = 1; x = 0; fn_00bc5730(&x, 0, 1, 1, 84, 0, &a); fn_000f3818(1); fn_000f382c(x); } }
