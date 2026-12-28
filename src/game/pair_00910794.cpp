#include "wkc2.h"
struct N { u32 z[2]; const char** n; }; extern "C" { N* fn_00bcbb30(void*, u16, int); extern const char g_00910794_0[]; } extern "C" static void* __attribute__((noinline,pure)) stub_009106cc(void* p0) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

extern "C" {
extern "C" const char* fn_00910794(void* s, u16 k) { N* n = fn_00bcbb30(stub_009106cc(s), k, 0); if (n->n && *n->n) return *n->n; return g_00910794_0; }
}
