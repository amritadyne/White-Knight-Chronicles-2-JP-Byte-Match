#include "wkc2.h"
#include "wkc2.h"
struct T { int a, b, c; u32 col; u64 z : 32; u64 k : 29; u64 f : 3; }; extern "C" { void fn_0004f344(void*, int, int, int, T*); void* fn_0004eb20(void*, int, int, int); }
extern "C" void* fn_00044470(void* m, int a, int b, int c) { T t; t.c = 0; t.col = 0xdcd7d2ff; t.k = 512; t.f = 0; fn_0004f344(m, a, b, c, &t); return fn_0004eb20(m, a, b, c); }
