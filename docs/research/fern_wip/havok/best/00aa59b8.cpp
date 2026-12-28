#include "wkc2.h"
extern "C" { int fn_00bc97a0(const char*, const char*); char* fn_00bc87a0(char*, const char*); }
static const char* __attribute__((noinline)) stub_00aa5934(const char*, char*) { const char* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static const char* __attribute__((noinline)) stub_00aa56f0(const char*, char*, const char*, const char*) { const char* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static inline int cm(char* b, char* c, const char* k, char* o) { const char* v = stub_00aa56f0(b, c, "=", "\t "); if (fn_00bc97a0(c, k)) return 0; fn_00bc87a0(o, v); return 1; }
int f(const char& s, const char* k, char* o) { char b[1024]; char c[1024]; if (&s) for (const char* p = &s; (p = stub_00aa5934(p, b)), *p || b[0];) if (cm(b, c, k, o)) return 1; return 0; }
// as ._Z1fRKcPS_Pc 00aa59b8
