#include "wkc2.h"
struct Jb { int m_0; u8 m_4; int m_8; u32 m_12; int y[9]; int m_52, m_56; int y2[2]; int m_68, m_72; int y3; } __attribute__((aligned(16)));
struct Ou { int a[12]; };
extern "C" { int fn_00a343e4(Jb*, Ou*, void*); void* memset(void*, int, u32); }
u32 f(int a, void* b, int c, int d, int e) { Jb j; Ou o; __builtin_memset(&j, 0, sizeof(j)); j.m_4 = 80; j.m_8 = c; j.m_12 = 0xffff; j.m_72 = e; j.m_68 = 0; return fn_00a343e4(&j, &o, b); j.m_52 = 256; j.m_56 = d; j.m_0 = a; }
// as ._Z1fiPviii 00a59228
