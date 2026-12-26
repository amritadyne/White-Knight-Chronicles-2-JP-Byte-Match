import nl1; from nl1 import *
F.clear()
from mam import main
P=[]
for lp in ('for (int y = 0; ; ) { @ y++; s += 64; if (y == 4) break; d += 64; }','for (int y = 0; y < 4; y++) { @ s += 64; d += 64; }','for (int y = 0; ; d += 64) { @ y++; s += 64; if (y == 4) break; }','int y = 0; while (1) { @ s += 64; if (++y == 4) break; d += 64; }'):
 for y in ('int','u32','long long'):
  for inn in ('for (int x = 0; x < 16; x++) { d[t[0]] = q[0]; d[t[1]] = q[1]; d[t[2]] = q[2]; d[t[3]] = q[3]; t += 4; q += 4; }','for (int x = 0; x < 16; x++) { for (int k = 0; k < 4; k++) d[t[k]] = q[k]; t += 4; q += 4; }','for (int x = 0; x < 16; x++) { u32 a = t[0], b = t[1], c = t[2], e = t[3]; d[a] = q[0]; d[b] = q[1]; d[c] = q[2]; d[e] = q[3]; t += 4; q += 4; }','for (int x = 0; x < 16; x++, q += 4, t += 4) { for (int k = 0; k < 4; k++) d[t[k]] = q[k]; }','cp4(d, q, t);'):
   for de in ('const u8* q = s; const u32* t = tb + (y & 1) * 64;','const u32* t = tb + (y & 1) * 64; const u8* q = s;','const u8* q = s; const u32* t = tb2[y & 1];'):
    if 'cp4' in inn:
      b=de+' cp4(d, q, t);'
    else: b=de+' '+inn
    P.append(SA+'extern const u32 tb[128] __asm__("lbl_tb"); extern const u32 tb2[2][64] __asm__("lbl_tb");\nstatic inline void cp4(u8* d, const u8* q, const u32* t) { for (int x = 0; x < 16; x++) { for (int k = 0; k < 4; k++) d[t[k]] = q[k]; t += 4; q += 4; } }\nint f(const u8* s, u8* d) { %s return 0; }'%lp.replace('int y','%s y'%y).replace('@',b))
C('00b850ac','PKhPh',*P)
if __name__=='__main__': main()
