#include "wkc2.h"
struct Sb { char z[44]; void* m_44; }; extern "C" { void fn_0105af08(void*, int); void fn_0105af28(void*); int fn_00b31d50(void*); void fn_00b3227c(Sb*); int fn_00bcdc80(const char*, ...); }
struct Mu { u32 z[6]; void lock() { fn_0105af08(this, 0); } void unlock() { fn_0105af28(this); } }; struct Gb { char z[1864]; Mu m_1864; }; Gb g_01550498_;
void f(Sb* p) { g_01550498_.m_1864.lock(); if (!fn_00b31d50(p->m_44)) { fn_00bcdc80("global SharedBuffer object!!! "); __asm__ volatile ("tw 31,1,1"); } fn_00b3227c(p); g_01550498_.m_1864.unlock(); }
// as ._Z1fP2Sb 00b2f3c0
