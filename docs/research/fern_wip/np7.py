import re,itertools; from ng5 import *
from par import par
import sweep
F.clear()
REG={3:'a',4:'b',5:'c',6:'d'}
def sc(n):
    ps=', '.join('u64 a%d'%i for i in range(n)); rs=' '.join('register u64 p%d __asm__("%d") = a%d;'%(i,3+i,i) for i in range(n))
    cl=', '.join('"%s"'%r for r in ['r0']+['r%d'%k for k in range(3+n,11)]+['r12','lr','ctr','xer','cr0','cr1','cr5','cr6','cr7','memory'])
    return 'static inline int sc%d(%s, int k) { %s register u64 n __asm__("11") = k; __asm__ volatile ("sc" : %s, "+r"(n) : : %s); return p0; }\n'%(n,ps,rs,', '.join('"+r"(p%d)'%i for i in range(n)),cl)
H=SA+'''#include <altivec.h>
'''+sc(2)+sc(3)+sc(4)+'''
struct Sp; extern "C" int fn_01059468(Sp*, u32, u8*, int);
struct Ma { u32 p, r, s, a; u64 k; int f; u32 pad; char n[8]; };
struct Ca { u32 s; int f; u64 k; char n[8]; };
struct Ea { u32 p; int t; char n[8]; };
struct R { u8 a, b; short h[31]; u64 st; u32 w72, w76, w80, mx, cv; Sp* s; u32 eq, port; void* f0; void* f1; void* f2; u16 n; u16 z[5]; u64 d[256]; };
extern u8 x0[] __asm__("lbl_x0"), x1[] __asm__("lbl_x1"), x2[] __asm__("lbl_x2");
'''
CK='if (!t) return 0x80410a11; if ((u32)t & 127) return 0x80410a10; '
MA=['Ma ma; ma.p = 2; ma.r = 32; ma.s = 512; ma.a = 8192; ma.f = 0; ma.n[0] = 0; ']
SY='u32 mx, cv, eq; u8 port; '+MA[0]+'int r = sc2((u32)&mx, (u32)&ma, 100); if (r) return r; Ca ca; ca.s = 512; ca.f = 0; ca.n[0] = 0; r = sc3((u32)&cv, mx, (u32)&ca, 105); if (r) return r; Ea ea; ea.p = 2; ea.t = 1; ea.n[0] = 0; r = sc4((u32)&eq, (u32)&ea, 0, 7, 128); if (r) return r; r = fn_01059468(s, eq, &port, 1); if (r) return r; '
LP=['for (int i = 0; i < n + 1; i++) { if (i == n) t->d[i] = ((u64)(u32)t->d & ~7ULL) | 3; else t->d[i] = 127; } ','for (u32 i = 0; i < n + 1; i++) { if (i != n) t->d[i] = 127; else t->d[i] = ((u64)(u32)t->d & ~7ULL) | 3; } ','for (int i = 0; i <= n; i++) { if (i != n) t->d[i] = 127; else t->d[i] = ((u64)(u32)t->d & ~7ULL) | 3; } ']
VZ=['{ vector unsigned int z = {0, 0, 0, 0}; vector unsigned int* p = (vector unsigned int*)t; p[0] = z; p[1] = z; p[2] = z; p[3] = z; p[4] = z; p[5] = z; p[6] = z; p[7] = z; } ','__builtin_memset(t, 0, 128); ','{ vector unsigned int z = vec_splat_u32(0); for (int i = 0; i < 8; i++) vec_st(z, i * 16, (unsigned int*)t); } ','{ vector unsigned char z = vec_xor(z, z); for (int i = 0; i < 128; i += 16) vec_st(z, i, (unsigned char*)t); } ']
HL=['t->a = 0; t->b = 0; for (int i = 0; i < 31; i++) t->h[i] = -1; ']
FN=['t->mx = mx; t->cv = cv; t->s = s; t->eq = eq; t->port = port; t->f0 = x0; t->f1 = x1; t->f2 = x2; t->n = n; t->w72 = 0; t->w76 = 0; t->w80 = 0; return 0;']
for l,v,h,f_ in itertools.product(LP,VZ,HL,FN):
  for sg in ('R* t, u32 n, Sp* s','R* t, int n, Sp* s'):
    C('00b76218','P1R%sP2Sp'%('j' if 'u32 n' in sg else 'i'),H+'int f(%s) { %s%s%s%s%s%s }'%(sg,CK,SY,l,v,h,f_))
if __name__=='__main__': par('00b76218',F['00b76218'],120)
