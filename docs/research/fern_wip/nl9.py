import nl8; from nl8 import *
F.clear()
P=[]
c2=core.replace('u32 q = s;','u32 q = s; s += 64;'); c3=core.replace('u32 q = s;','u32 q = s + y * 64;')
for y in ('int','u32','long long','u64'):
  for lp in ('for (Y y = 0; ; ) { @2 if (++y == 4) break; d += 64; }','for (Y y = 0; ; ) { @ s += 64; y++; if (y == 4) break; d += 64; }','for (Y y = 0; ; d += 64) { @ s += 64; if (++y == 4) return 0; }','for (Y y = 0; ; ) { @2 y++; if (y == 4) break; d += 64; }','for (Y y = 0; y < 4; y++) { @3 d += 64; }','for (Y y = 0; y != 4; y++) { @2 d += 64; }','for (Y y = 0; y < 4; y++) { @2 d += 64; }','for (Y y = 0; y < 4; y++, d += 64) { @2 }','for (Y y = 0; y != 4; y++, d += 64) { @3 }','Y y = 0; Y n; do { @ n = y + 1; s += 64; if (n == 4) return 0; y = n; d += 64; } while (1);'):
    P.append(z[:i]+lp.replace('Y y',y+' y').replace('Y n',y+' n').replace('@2',c2).replace('@3',c3).replace('@',core)+' return 0; }')
C('00b850ac',sg,*P)
if __name__=='__main__': main()
