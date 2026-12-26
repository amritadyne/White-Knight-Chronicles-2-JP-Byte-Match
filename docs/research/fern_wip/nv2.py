import re,itertools,os; from ng5 import *
from par import par
F.clear()
M='''#define ROR(x, n) (((x) >> (n)) | ((x) << (32 - (n))))
extern const u32 K[] __asm__("lbl_011be888");
'''
CH=['(e & f_) ^ (~e & g)','(e & f_) ^ (g & ~e)']; MJ=['((a & (b | c)) | (b & c))','(((b ^ c) & a) ^ (b & c))','((a & (b ^ c)) ^ (b & c))']
CP=['for (int i = 0; i < 16; i++) w[i] = d[i]; ','for (u32 i = 0; i < 16; i++) w[i] = d[i]; ']
EX=['for (int i = 16; i < 64; i++) w[i] = (ROR(w[i-2], 17) ^ ROR(w[i-2], 19) ^ (w[i-2] >> 10)) + w[i-7] + (ROR(w[i-15], 7) ^ ROR(w[i-15], 18) ^ (w[i-15] >> 3)) + w[i-16]; ',
'for (int i = 16; i < 64; i++) w[i] = w[i-16] + (ROR(w[i-15], 7) ^ ROR(w[i-15], 18) ^ (w[i-15] >> 3)) + w[i-7] + (ROR(w[i-2], 17) ^ ROR(w[i-2], 19) ^ (w[i-2] >> 10)); ',
'for (int i = 0; i < 48; i++) w[i+16] = (ROR(w[i+14], 17) ^ ROR(w[i+14], 19) ^ (w[i+14] >> 10)) + w[i+9] + (ROR(w[i+1], 7) ^ ROR(w[i+1], 18) ^ (w[i+1] >> 3)) + w[i]; ']
for cp,ex,ch,mj in itertools.product(CP[:1],EX,CH[:1],MJ[1:]):
 for w_ in ('u32 w[64]',):
  for rd in range(3):
   t1=['h + (ROR(e, 6) ^ ROR(e, 11) ^ ROR(e, 25)) + (%s) + K[i] + w[i]'%ch,'(ROR(e, 6) ^ ROR(e, 11) ^ ROR(e, 25)) + h + K[i] + ((%s) + w[i])'%ch][rd%2]
   for st in range(3):
    pre=['u32 a = s[0], b = s[1], c = s[2], dd = s[3], e = s[4], f_ = s[5], g = s[6], h = s[7]; ','u32 a = s[0]; u32 b = s[1]; u32 c = s[2]; u32 dd = s[3]; u32 e = s[4]; u32 f_ = s[5]; u32 g = s[6]; u32 h = s[7]; ','u32 *pa = &s[0], *pb = &s[1], *pc = &s[2], *pd = &s[3], *pe = &s[4], *pf = &s[5], *pg = &s[6], *ph = &s[7]; u32 a = *pa, b = *pb, c = *pc, dd = *pd, e = *pe, f_ = *pf, g = *pg, h = *ph; '][st]
    if st==1: continue
    post='s[0] += a; s[1] += b; s[2] += c; s[3] += dd; s[4] += e; s[5] += f_; s[6] += g; s[7] += h; ' if st<2 else '*pa += a; *pb += b; *pc += c; *pd += dd; *pe += e; *pf += f_; *pg += g; *ph += h; '
    body='u32 t1 = %s; u32 t2 = (ROR(a, 2) ^ ROR(a, 13) ^ ROR(a, 22)) + %s; h = g; g = f_; f_ = e; e = dd + t1; dd = c; c = b; b = a; a = t1 + t2; '%(t1,mj)
    C('00b8a4b4','PKjPj','#include "wkc2.h"\n'+M+'void f(const u32* d, u32* s) { %s; %s%s%sfor (int i = 0; i < 64; i++) { %s} %s}'%(w_,cp,ex,pre,body,post))
if __name__=='__main__': r=par('00b8a4b4',F['00b8a4b4'],110); print([(x[0],x[2][-7:-4]) for x in r][:40])
