from rr3 import *
# 00a49ecc
z=open(S+'/gm/u2_00a4b704.cpp').read()
H='#include "wkc2.h"\ntypedef unsigned long long u64;\nextern "C" { void fn_00a40130(const u8*, u8*); void fn_00a401d8(const u8*, u16*); void fn_00bc8580(void*, const void*, u32); static int __attribute__((noinline)) stub_00a49414(u32) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }\nstruct Cn { u32 m_0; char z1[64]; void* m_68; char z2[20]; void (*m_92)(void*, u32, u16, void*, u32, u16, void*, u16, u32); int z3; u16 m_100, m_102; };\n'
H=H.replace('m_100, m_102','m_102h, m_102')
H=H.replace('u16 m_102h, m_102','u32 m_100')
V=[]
for R in ('u32','u64','int'):
 for o in ('u32',):
  for sw in (0,1):
   core='''u8 l = 0; u16 off = 0; u8 op; u16 cid = 0xffffX; u16 psm = 0; u16 v; u16 a[1024]; u8 u[128];'''
   b=''
 pass
