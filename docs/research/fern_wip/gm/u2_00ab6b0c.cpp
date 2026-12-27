#include "wkc2.h"
struct Pm { u32 z; u64* m_4; u64* m_8; u32 z2; const char* m_16; }; extern "C" const char* fn_00ab556c(const char*, char*, const char*, const char*);
static u32 __attribute__((noinline)) stub_00ab6a40(const char*) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
long long f(void* a, void* q, Pm* p) { char b[256]; const char* s = fn_00ab556c(p->m_16, b, ",", " \t"); *p->m_4 = stub_00ab6a40(b); fn_00ab556c(s, b, ",", " \t"); *p->m_8 = stub_00ab6a40(b); if (*p->m_4 == 0 || *p->m_8 == 0) return -1; return 0; }
// as ._Z1fPvS_P2Pm 00ab6b0c
