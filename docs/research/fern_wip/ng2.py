import sys,os,itertools
import ng1; from ng1 import *
F.clear()
from mam import main
P=[]
for xt,yt in itertools.product(('int','u32'),('int','u32')):
 for T in ('u8 t = r[64 + x * 4 + k]; r[64 + x * 4 + k] = r[32 + x * 4 + k]; r[32 + x * 4 + k] = t;',):
  I_='for (%s x = 0; x < 8; x++) for (int k = 0; k < 4; k++) { %s }'%(xt,T)
  for RR in ('u8* r = p + y * 64;','u8* r = p + (y << 6);','u8* r = &p[y * 64];'):
   for ol in ('Y y = 0; for (;;) { R I y += 2; if (y == 16) break; }','for (Y y = 0; y < 16; y += 2) { R I if (y == 14) break; }','for (Y y = 0; ; ) { R I if (y == 14) break; y += 2; }','Y y = 0; l: { R I } if (y != 14) { y += 2; goto l; }','for (Y y = 0; ; y += 2) { if (y == 16) break; R I }','for (Y y = 0; y != 16; y += 2) { R I }','Y y = 0; do { R I y += 2; } while (y != 16);','Y y = 0; do { R I y += 2; } while (y < 16);','Y y = 0; while (1) { R I if (y == 14) return; y += 2; }','for (Y h = 0; h < 8; h++) { Y y = h * 2; R I }','for (Y y = 0; y <= 14; y += 2) { R I }','for (Y y = 0; ; y += 2) { R I if (y >= 14) break; }','for (Y y = 0; y < 15; y += 2) { R I }','for (Y y = 0; y < 16; y++) { if (y & 1) continue; R I }'):
    P.append(hd4+'void f(u8* p) { %s }'%ol.replace('Y ',yt+' ').replace('R ',RR+' ').replace('I ',I_+' '))
C('00b84fa0','Ph',*P)
if __name__=='__main__': main()
