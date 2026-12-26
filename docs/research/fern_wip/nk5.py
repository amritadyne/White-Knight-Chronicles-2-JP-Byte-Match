import sys,os,itertools
import ng5; from ng5 import *
F.clear()
from mam import main
SW={'r':'u8 t = r[64 + x * 4 + k]; r[64 + x * 4 + k] = r[32 + x * 4 + k]; r[32 + x * 4 + k] = t;'}
IN='for (int x = 0; x < 8; x++) for (int k = 0; k < 4; k++) { %s }'%SW['r']
IN2='for (int x = 0; x < 8; x++) { for (int k = 0; k < 4; k++) { %s } }'%SW['r'].replace('x * 4 + k','k + x * 4')
P=[]
for q in (IN,IN2):
 for f in ('u8* r = p; int y = 0; for (;;) { @ y += 2; if (y == 16) break; r += 128; }',
  'u8* r = p; for (int y = 0; ; r += 128) { @ if ((y += 2) == 16) break; }',
  'u8* r = p; for (int y = 0; ; r += 128) { @ if (y == 14) break; y += 2; }',
  'u8* r = p; int y = 0; for (;;) { @ bool l = y == 14; y += 2; if (l) break; r += 128; }',
  'u8* r = p; int y = 0; while (1) { @ int o = y; y += 2; if (o == 14) return; r += 128; }',
  'for (int y = 0; y < 16; y += 2) { u8* r = p + y * 64; @ }',
  'for (int y = 0; y < 16; y += 2) { u8* r = &p[y * 64]; @ }',
  'for (u32 y = 0; y < 16; y += 2) { u8* r = p + y * 64; @ }',
  'for (u32 y = 0; y != 16; y += 2) { u8* r = p + y * 64; @ }',
  'for (int y = 0; y != 16; y += 2) { u8* r = p + y * 64; @ }',
  'u8* r = p; for (int y = 0; y < 16; y += 2, r += 128) { @ }',
  'u8* r = p; for (int y = 0; y != 16; y += 2) { @ r += 128; }',
  'for (int y = 0; ; y += 2) { u8* r = p + y * 64; @ if (y == 14) return; }',
  'int y = 0; for (;;) { u8* r = p + y * 64; @ int o = y; y += 2; if (o == 14) break; }',
  'int y = 0; do { u8* r = p + y * 64; @ } while ((y += 2) != 16);',
  'int y = 0; do { u8* r = p + y * 64; @ } while (y != 14 && (y += 2));',
  'u8* r = p; int y = 0; do { @ } while (y != 14 ? (y += 2, r += 128, true) : false);'):
  P.append(SA+'void f(u8* p) { %s }'%f.replace('@',q))
C('00b84fa0','Ph',*P)
if __name__=='__main__': main()
