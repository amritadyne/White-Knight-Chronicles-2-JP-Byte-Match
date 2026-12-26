from ng5 import *
F.clear()
from mam import main
P=[]
L='u32 a = T0, b = T1, c = T2, e = T3; '
for bd in (L+'d[a] = q[0]; d[b] = q[1]; d[c] = q[2]; d[e] = q[3];','u8* a = d + T0; u8* b = d + T1; u8* c = d + T2; u8* e = d + T3; *a = q[0]; *b = q[1]; *c = q[2]; *e = q[3];'):
 for tt,ti,te in (('const u32* t = tb + (y & 1) * 64;','t[%d]','t += 4;'),('','tb[(y & 1) * 64 + x * 4 + %d]',''),('const u32* t = tb + (y & 1) * 64;','t[x * 4 + %d]',''),('const u32* t = tb2[y & 1];','t[%d]','t += 4;')):
  for qq,qe in (('q += 4;',0),('',1)):
   for lp in ('for (int y = 0; y < 4; y++) { @ s += 64; d += 64; }','for (int y = 0; ; ) { @ y++; s += 64; if (y == 4) break; d += 64; }'):
    b=bd
    for i in range(4): b=b.replace('T%d'%i,ti%i)
    if qe: b=re.sub(r'q\[(\d)\]',r'q[x * 4 + \1]',b)
    P.append(SA+'extern const u32 tb[128] __asm__("lbl_tb"); extern const u32 tb2[2][64] __asm__("lbl_tb");\nint f(const u8* s, u8* d) { %s return 0; }'%lp.replace('@','const u8* q = s; %s for (int x = 0; x < 16; x++) { %s %s %s }'%(tt,b,te,qq)))
C('00b850ac','PKhPh',*P)
if __name__=='__main__': main()
