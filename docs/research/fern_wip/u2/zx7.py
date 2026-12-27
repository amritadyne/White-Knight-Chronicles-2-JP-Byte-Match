exec(open(__import__('os').environ['S']+'/u2/f1.py').read().replace('def go','def go_old')) if 0 else None
import os,bat,sys
S=os.environ['S']
h='#include "wkc2.h"\nstruct Hs { u32 m_0; u32 m_4; u16 (*m_8)[2]; };\nstatic void __attribute__((noinline)) stub_00a4516c(Hs**) { __asm__ volatile ("" : : : "memory"); }\n'
y='if (c >= t->m_4) o[k] = 0xffff; else o[k] = t->m_8[c][0]; k++;'
V=[]
N=['int m = 1 << b; if (p[i] & m)','if (*(p + i) & m1(b))','u32 m = 1 << b; if (p[i] & m)','int v = p[i] & (1 << b); if (v)','if ((p[i] & (1 << b)) == 1 << b)','if ((one << b) & p[i])','if ((s64)(p[i] & (1 << b)))','u8 v = p[i]; if ((1 << b) & v)','if ((p[i] & (1 << b)) > 0)','int m = 1; m <<= b; if (m & p[i])']
for nl in N:
    V.append(h+'static inline int m1(int b) { return 1 << b; }\nvoid f(const u8* p, u32 n, u32 s, u16* o, u32* cnt, Hs* t) { if (!p) return; if (!t) stub_00a4516c(&t); if (t->m_0 && t->m_4 > s) { %su32 k = 0; for (u32 i = 0; i < n; i++) { for (int b = 0; b < 8; b++) { u16 c = s + i * 8 + b; %s { %s } } } *cnt = (u16)k; } else { *o = 0xffff; *cnt = 1; } }\n// as ._Z1fPKhjjPtPjP2Hs 00a457f0\n'%('int one = 1; ' if 'one' in nl else '',nl,y))
r,D=bat.score('00a457f0',V,fl=['-O2']); print(r)
for k in (0,1,4): bat.show('00a457f0',D[k],700)
