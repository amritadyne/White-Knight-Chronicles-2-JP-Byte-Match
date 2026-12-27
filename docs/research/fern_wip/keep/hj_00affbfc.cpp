#include "wkc2.h"
struct Im { u8 m_0; char z[7]; u16 m_8, m_10; int y; void* m_16; }; struct Tx { u8 m_0, m_1, m_2, m_3, m_4, m_5, m_6, m_7; u32 m_8; int m_12[3]; void* m_24; int m_28[3]; u8 m_40, m_41; int m_44, m_48; u16 m_52, m_54, m_56, m_58; };
static __attribute__((noinline)) u8 x_(int a) { __asm__ volatile("" : : "r"(a) : "memory"); return a; }
extern "C" u8 fn_00b7798c(int);
void f(Tx* t, const Im* i, u32 o) { t->m_1 = 0; t->m_2 = fn_00b7798c(i->m_0 & 0x9f); t->m_0 = (i->m_0 & 32) ? 1 : 2; t->m_3 = 1; t->m_4 = 0; t->m_8 = o; t->m_5 = 0; t->m_24 = i->m_16; t->m_40 = 2; t->m_41 = 0; t->m_6 = 0; t->m_7 = 0; t->m_52 = i->m_8; t->m_54 = i->m_10; t->m_58 = 0; t->m_48 = 64; for (int j = 0; j < 3; j++) { t->m_12[j] = 0; t->m_28[j] = 64; } t->m_44 = 0; t->m_56 = 0; }
// as ._Z1fP2TxPK2Imj 00affbfc
