from rd8 import *
import re
# 4058c
s=open(S+'/gm/o3_00b3fa38.cpp').read()
A='00b4058c'; V=[]
h='''#include "wkc2.h"
struct Bf { u32* m_0; u32 m_4; u32 m_8; u32 m_12; u32 m_16; void al(int k) { u32 r = (m_16 & 15) >> 2; ALN } };
struct Tk { u32 a, b; Bf* m_8; }; extern "C" void fn_00b402b8(Bf*, int);
'''
ALS=['if (m_16 & 15) { u32 n = 4 - r; u32* p = (u32*)m_16; for (u32 i = 0; i < n; i++) p[i] = 0; m_16 = m_16 + n * 4; }','u32 q = m_16; if (q & 15) { u32 n = 4 - ((q & 15) >> 2); u32* p = (u32*)q; for (u32 i = 0; i < n; i++) *p++ = 0; m_16 = q + n * 4; }','if (m_16 & 15) { u32 n = 4 - ((m_16 & 15) >> 2); u32* p = (u32*)m_16; for (u32 i = n; i; i--) *p++ = 0; m_16 += n * 4; }']
BD=['u32 p = b->m_16; u32 e = p + n; u32 l = (p + 128) & ~127; b->m_16 = p + 4; u32 o = b->m_0[0]; u32 a = p - o + b->m_0[1]; HH *(u32*)p = a | 0x20000000; if (e > l) { a += l - p; do { *(u32*)l = a | 0x20000000; l += 128; a += 128; } while (e > l); b->m_16 = l - 124; } b->m_16 = e; return (void*)p;',
'u32 p = b->m_16; b->m_16 = p + 4; u32 a = p - b->m_0[0] + b->m_0[1]; *(u32*)p = a | 0x20000000; u32 e = p + n; for (u32 l = (p + 128) & ~127; l < e; l += 128) { *(u32*)l = (a + (l - p)) | 0x20000000; b->m_16 = l + 4; } b->m_16 = e; return (void*)p;',
'u32 p = b->m_16; b->m_16 = p + 4; u32 a = p - b->m_0[0] + b->m_0[1]; *(u32*)p = a | 0x20000000; u32 e = p + n; u32 l = (p + 128) & ~127; a += l - p; for (; l < e; l += 128, a += 128) { *(u32*)l = a | 0x20000000; b->m_16 = l + 4; } b->m_16 = e; return (void*)p;']
for al in ALS:
 for b in BD:
  for ck in ('if (t->m_8->m_4 < n) __asm__ volatile ("tw 31,1,1"); fn_00b402b8(t->m_8, 0); Bf* b = t->m_8; b->al(0); ',):
   V.append(h.replace('ALN',al)+'void* f(Tk* t, u32 n) { '+ck+b.replace('HH ','')+' }\n// as ._Z1fP2Tkj 00b4058c\n')
   V.append(h.replace('u32 r = (m_16 & 15) >> 2; ALN','').replace('struct Tk','struct B2 { u32 z[2]; u32 m_16; void al() { '+al+' } void st(u32 e) { m_16 = e; } };\nstruct Tk')+'void* f(Tk* t, u32 n) { '+ck.replace('b->al(0);','B2* c = (B2*)&b->m_8; c->al();')+b.replace('HH ','').replace('b->m_16','c->m_16')+' }\n// as ._Z1fP2Tkj 00b4058c\n')
g3(A,V,1500)
print('----'); V=[]
BD=['u32* o = b->m_0; u32 p = b->m_16; b->m_16 = p + 4; u32 a = p - o[0] + o[1]; u32 l = (p + 128) & ~127; u32 e = p + n; *(u32*)p = a | 0x20000000; LL b->m_16 = e; return (void*)p;','u32 p = b->m_16; u32 e = p + n; u32 l = (p + 128) & ~127; u32* o = b->m_0; b->m_16 = p + 4; u32 a = p - o[0] + o[1]; *(u32*)p = a | 0x20000000; LL b->m_16 = e; return (void*)p;','u32 p = b->m_16; u32 l = (p + 128) & ~127; u32* o = b->m_0; u32 e = p + n; b->m_16 = p + 4; u32 a = p - o[0] + o[1]; *(u32*)p = a | 0x20000000; LL b->m_16 = e; return (void*)p;']
LL=['if (e > l) { a += l - p; do { *(u32*)l = a | 0x20000000; l += 128; a += 128; } while (e > l); b->m_16 = l - 124; }','for (; e > l; l += 128) { b->m_16 = l + 4; *(u32*)l = (l - p + a) | 0x20000000; }','if (e > l) { a += l - p; do { b->m_16 = l + 4; *(u32*)l = a | 0x20000000; l += 128; a += 128; } while (e > l); }','while (e > l) { *(u32*)l = (a + (l - p)) | 0x20000000; b->m_16 = l + 4; l += 128; }']
for al in ALS:
 for b in BD:
  for l in LL:
   for ty in (0,1):
    b2=b.replace('LL',l)
    ck='if (t->m_8->m_4 < n) __asm__ volatile ("tw 31,1,1"); fn_00b402b8(t->m_8, 0); Bf* b = t->m_8; b->al(0); '
    if ty: V.append(h.replace('ALN',al)+'void* f(Tk* t, u32 n) { '+ck+b2+' }\n// as ._Z1fP2Tkj 00b4058c\n')
    else: V.append(h.replace('u32 r = (m_16 & 15) >> 2; ALN','').replace('struct Tk','struct B2 { u32 z[2]; u32 m_16; void al() { '+al+' } void st(u32 e) { m_16 = e; } };\nstruct Tk')+'void* f(Tk* t, u32 n) { '+ck.replace('b->al(0);','B2* c = (B2*)&b->m_8; c->al();')+b2.replace('b->m_16','c->m_16')+' }\n// as ._Z1fP2Tkj 00b4058c\n')
g3(A,V,1500)
