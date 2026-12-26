import re,itertools,os; from ng5 import *
from par import par
F.clear()
b=open(os.environ['S']+'/keep/ga_00b8a4b4.cpp').read(); b=b[b.index('#include'):b.index('// as')]
old='for (int i = 0; i < 16; i++) w[i] = ((const u32*)d)[i]; '; assert old in b
N=['for (u32 *p = w, *e = w + 16; p < e; ) *p++ = *d++; ','for (u32* p = w; p != w + 16; ) *p++ = *d++; ','for (int i = 16; i > 0; i--) { w[16 - i] = d[16 - i]; } ','for (int i = 0; i < 64; i += 4) *(u32*)((u8*)w + i) = *(const u32*)((const u8*)d + i); ','for (int i = 0; i < 16; i++) { __asm__ volatile("" : : : "memory"); w[i] = d[i]; } ','for (int i = 0; i < 16; i++) { u32 x; __asm__("" : "=r"(x) : "0"(d[i])); w[i] = x; } ','cp(w, d, 16); ','cp2(w, d, 64); ','bs(w, d); ','int i = 0; do { w[i] = d[i]; i++; } while (i < 16); ','int i = 0; while (1) { if (i >= 16) break; w[i] = d[i]; i++; } ','for (int i = 0; i <= 15; i++) { w[i] = d[i]; if (i == 100) break; } ','for (int i = 0; i < 16; i++) w[i] = ((d[i] >> 24) << 24) | (((d[i] >> 16) & 255) << 16) | (((d[i] >> 8) & 255) << 8) | (d[i] & 255); ','for (int i = 0; i < 16; i++) { const u8* q = (const u8*)&d[i]; w[i] = *(const u32*)q; } ','for (long i = 0; i < 16; i++) w[i] = d[i]; ','for (short i = 0; i < 16; i++) w[i] = d[i]; ','for (u8 i = 0; i < 16; i++) w[i] = d[i]; ','for (int i = 0; i < 16; i++) { w[i] = d[i]; } for (int i = 0; i < 0; i++) w[i] = 0; ','for (u64 i = 0; i < 16; i++) w[i] = d[i]; ']
b=b.replace('void f(','''static inline void cp(u32* a, const u32* b, int n) { for (int i = 0; i < n; i++) a[i] = b[i]; }
static inline void cp2(void* a, const void* b, u32 n) { for (u32 i = 0; i < n / 4; i++) ((u32*)a)[i] = ((const u32*)b)[i]; }
static inline void bs(u32* w, const u32* d) { u32 i; for (i = 0; i < 16; i++) { w[i] = d[i]; } }
void f(''')
for n in N: 
    C('00b8a4b4','PKjPj',b.replace(old,n)); C('00b8a4b4','PKjPj',b.replace(old,n).replace('u32 w[64]','union { u32 w[64]; u8 b[256]; }'))
if __name__=='__main__': r=par('00b8a4b4',F['00b8a4b4'],5); print([(x[0],x[2][-7:-4]) for x in r][:40])
