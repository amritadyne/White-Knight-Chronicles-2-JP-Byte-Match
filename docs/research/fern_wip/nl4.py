from ng5 import *
F.clear()
from mam import main
P=[]
for q in ('const u8* q = s;','const s8* q = (const s8*)s;'):
 for inn in ('for (int k = 0; k < 4; k++) d[tb[(y & 1) * 64 + x * 4 + k]] = q[k]; q += 4;','for (int k = 0; k < 4; k++) d[tb[(y & 1) * 64 + x * 4 + k]] = *q++;','d[tb[(y & 1) * 64 + x * 4]] = q[0]; d[tb[(y & 1) * 64 + x * 4 + 1]] = q[1]; d[tb[(y & 1) * 64 + x * 4 + 2]] = q[2]; d[tb[(y & 1) * 64 + x * 4 + 3]] = q[3]; q += 4;'):
  for lp in ('for (int y = 0; y < 4; y++) { @ s += 64; d += 64; }','for (int y = 0; ; ) { @ y++; s += 64; if (y == 4) break; d += 64; }','for (u32 y = 0; y < 4; y++) { @ s += 64; d += 64; }'):
   for x in ('int','u32'):
    P.append(SA+'typedef signed char s8;\nextern const u32 tb[128] __asm__("lbl_tb");\nint f(const u8* s, u8* d) { %s return 0; }'%lp.replace('@',q+' for (%s x = 0; x < 16; x++) { %s }'%(x,inn)))
C('00b850ac','PKhPh',*P)
if __name__=='__main__': main()
