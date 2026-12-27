#include "wkc2.h"
struct Nd_00a96398 { Nd_00a96398* m_0; Nd_00a96398* m_4; int m_8; }; struct Sn_00a96398 : Nd_00a96398 { char z[100]; void* m_112; }; struct Gc_00a96398 { u32 z[2]; int m_8; u32 z2[8]; char m_44[20]; int m_64, m_68; }; struct Q_00a96398 { char z[24]; const char* m_24; char z1[92]; char m_120[16]; };
extern "C" { extern Gc_00a96398 g_01538a80_; static int __attribute__((noinline)) stub_00a93740(Sn_00a96398**) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } static void __attribute__((noinline)) stub_00a96130(void*) { __asm__ volatile ("" : : : "memory"); } static int __attribute__((noinline)) stub_00a9614c(void*, Sn_00a96398*, const char*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
void f_00a96398(Q_00a96398* p) { 
char* q = p->m_120; stub_00a96130(q); if (p->m_24 && p->m_24[0]) { Sn_00a96398** b = (Sn_00a96398**)__builtin_alloca(g_01538a80_.m_8 * 4); int n = stub_00a93740(b); for (int i = 0; i < n; i++) { Sn_00a96398* s = b[i]; if (s->m_112) { int w = g_01538a80_.m_64; w += stub_00a9614c(q, s, p->m_24); g_01538a80_.m_64 = w; } } } }
// as ._Z10f_00a96398P10Q_00a96398 00a96398
