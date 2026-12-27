#include "wkc2.h"
struct Sn_00a9d9c0 { char z0[4]; Sn_00a9d9c0* m_4; int m_8; int m_12; u8 m_16, m_17; short m_18; u32 z20; const char* m_24; u32 z28; short m_32; char z34[6]; short m_40; char z42[6]; float m_48, m_52; int z56; char m_60[52]; int m_112; char z116[96]; short m_212, m_214, m_216; char z218[71]; u8 m_289; char z290[2]; char m_292; u8 m_293; char z294[2]; u32 m_296; const char* m_300; char z304[81]; signed char m_385; short m_386; int m_388; float m_392; int z396[2]; float m_404; };
extern "C" { static Sn_00a9d9c0* __attribute__((noinline)) stub_00a9c84c(int, const char*) { Sn_00a9d9c0* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } void fn_00aa6e64(void*, int, int);  }
extern "C" { static int __attribute__((noinline)) stub_00a9c3ac(int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
void f_00a9d9c0(int id, int x) { Sn_00a9d9c0* s = stub_00a9c84c(id, "SetWet"); if (s) { int q = -128; if (x > -129) { q = x; if (x > 128) q = 128; } int k = stub_00a9c3ac(q); fn_00aa6e64(s->m_60, 11, k); } }
// as ._Z10f_00a9d9c0ii 00a9d9c0
