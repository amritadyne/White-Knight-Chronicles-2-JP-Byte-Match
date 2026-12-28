// flags: -O2
#include "wkc2.h"
struct Tk { u64 m_0; u16 m_8, m_10; u32 m_12, m_16, m_20; u32 m_24; u16 m_28, m_30; u32 m_32, m_36; u64 m_40; u64 m_48, m_56; char y[192]; }; extern "C" { void* fn_00bc80a0(void*, int, u32); extern char g_01333580_[]; extern char g_0000d510_[]; }
void f(Tk* t, void* a, void* b) { __builtin_memset(t, 0, 256); t->m_0 = (u32)g_01333580_; t->m_8 = ((u32)g_0000d510_ + 15) / 16; t->m_10 = 16; t->m_16 = 1; t->m_20 = 128; t->m_36 = 0; t->m_12 = 0; t->m_30 = 0; t->m_28 = 2816; t->m_56 = 0x3b8000000000ull | (u32)a; t->m_48 = 0x4000000000ull | (u32)b; }
// as ._Z1fP2TkPvS1_ 00b34634
