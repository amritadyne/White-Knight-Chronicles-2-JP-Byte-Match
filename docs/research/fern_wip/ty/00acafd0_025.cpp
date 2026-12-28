// flags: -O2
#include "wkc2.h"
struct Ov { char z[16]; u16 m_16, m_18; char m_20[256]; char m_276[256]; }; extern "C" { int fn_00bcdd80(const char*, const char*, u32); void fn_00ac85a8(const char*, char*); }
static int __attribute__((noinline)) stub_00ac7a50(char*, const char*, int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
int f(const char* s, const Ov* q, char* o) { u8 n = 0; char b[256]; if (q->m_16) { n = q->m_16; if (fn_00bcdd80(s, q->m_20, n)) return 0; } if (s[n] != 47 && s[n] != 0) return 0; stub_00ac7a50(b, q->m_276, 256); stub_00ac7a50(b + q->m_18, s + q->m_16, 256 - q->m_18); fn_00ac85a8(b, o); return 1; }
// as ._Z1fPKcPK2OvPc 00acafd0
