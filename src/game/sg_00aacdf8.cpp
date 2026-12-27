#include "wkc2.h"
extern "C" { extern int g_0141c3d0_[]; struct Nm_00aacdf8 { int z; const char* s; }; extern const char* g_01354990_[]; void fn_00ab5b60(const char*, ...); }
typedef long long s64; typedef unsigned long long u64; struct Hd_00aacdf8 { int z; int m_4; }; struct Rq_00aacdf8 { char op, st, a, b; Hd_00aacdf8* m_4; Hd_00aacdf8* m_8; int m_12; u32 m_16; u32 m_20; u64 m_24; int m_32; char m_36, m_37; };
void f_00aacdf8(const char* nm, Rq_00aacdf8* r) { if (g_0141c3d0_[0] & 8) fn_00ab5b60("%s%s D%d,Q%d,P%d,R%d(%s(%d,%d,%X) %X,%d(x2G)+%d,%d %s%s)\n", g_01354990_[0], nm, r->op, r->st, r->a, r->b, r->m_16, r->m_4 ? r->m_4->m_4 : -1, r->m_8 ? r->m_8->m_4 : -1, r->m_12, r->m_20, (u32)(r->m_24 >> 31), (int)(r->m_24 & 0x7fffffff), r->m_32, r->m_36 ? "R" : "-", r->m_37 ? "A" : "-"); }
// as ._Z10f_00aacdf8PKcP11Rq_00aacdf8 00aacdf8
