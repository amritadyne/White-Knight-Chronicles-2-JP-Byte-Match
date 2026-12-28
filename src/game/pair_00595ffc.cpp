#include "wkc2.h"
struct X { u16 v0, v1, v2, v3, v4, v5, v6, v7, v8, v9, v10, v11, v12, v13, v14, v15; }; extern "C" { X __attribute__((noinline)) stub_00594208(const X* p) { X r; __asm__ volatile ("" : "=m"(r) : "r"(p)); return r; } }
extern "C" {
extern "C" void fn_00595ffc(X* s) { *s = stub_00594208(s); }
}
