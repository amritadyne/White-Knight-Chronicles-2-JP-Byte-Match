// flags: -O2
#include "wkc2.h"
extern int g_0141b690_[]; extern void *g_0143156c_[], *g_01431570_[]; extern "C" void fn_00aa5d44(void*, const char*, int, const char*, ...);
struct Pt { char z[386]; s16 m_386; int m_388; float m_392; }; struct Pa { char z[16]; Pt* m_16; }; struct Ha { int z[3]; int m_12; Pt* m_16; }; struct Sq { char z[16]; Ha* m_16; char y[52]; int m_72, m_76; char x[10]; u8 m_90; char w[17]; int m_108; union { s8 m_112[4]; int m_c[5]; }; }; extern "C" bool fn_00a9c9f4(int);
int f(Sq* s) { u32 h__ = (u32)s; if (((Sq*)h__)->m_108 < 0) { if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxseq.c", 629, "loop underflow\n"); return 1; } if (!((Sq*)h__)->m_90) { Pt* t = ((Sq*)h__)->m_16->m_16; if (t->m_386 >= 0) { if (t->m_388 >= fn_00a9c9f4(t->m_386)) return 0; ((Sq*)h__)->m_76 -= (int)(t->m_392 * 986176.0f); ((Sq*)h__)->m_16->m_12 |= 256; } s8 c = ((Sq*)h__)->m_112[((Sq*)h__)->m_108]; if (c >= 0) { ((Sq*)h__)->m_112[((Sq*)h__)->m_108] = c - 1; if (c == 0) { goto pop; } } ((Sq*)h__)->m_72 = ((Sq*)h__)->m_c[((Sq*)h__)->m_108 + 1]; return 1; } pop: ((Sq*)h__)->m_108--; return 1; }
// as ._Z1fP2Sq 00a98f24
