#include "wkc2.h"
struct Pt_00a488c0 { u32 m_0; union { int m_4; u8 m_4b[4]; }; }; extern "C" { char* strncpy(char*, const char*, unsigned int); int sprintf(char*, const char*, ...); extern const char g_01201b80_[]; }
extern "C" void  fn_00a3f318(char*, u32);
void f_00a488c0(const Pt_00a488c0* p, char* o, u32 n) { u32 a = 0; switch (p->m_0) { default: strncpy(o, "ERROR", n); o[n - 1] = 0; break; case 1: case 2: case 3: strncpy(o, (const char*)p->m_4b, n); o[n - 1] = 0; break; case 9: sprintf(o, g_01201b80_, p->m_4); break; case 8: strncpy(o, "NAT Address", n); o[n - 1] = 0; break; case 4: case 5: case 6: case 7: { a = 0; __builtin_memcpy(&a, p->m_4b, 4); fn_00a3f318(o, a); break; } } }
// as ._Z10f_00a488c0PK11Pt_00a488c0Pcj 00a488c0
