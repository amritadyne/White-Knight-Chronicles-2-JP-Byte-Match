import nl8; from nl8 import *
F.clear()
P=[]
c4=core.replace('u32 q = s;','').replace('(q +','(s +').replace('q += 4;','s += 4;')
for y in ('int','u32','long long','u64'):
  for c in (core+' s = q;',c4):
   for lp in ('for (Y y = 0; ; ) { @ if (++y == 4) break; d += 64; }','for (Y y = 0; y < 4; y++) { @ d += 64; }','for (Y y = 0; y != 4; y++) { @ d += 64; }','for (Y y = 0; y < 4; y++, d += 64) { @ }','for (Y y = 0; ; ) { @ y++; if (y == 4) break; d += 64; }'):
    P.append(z[:i]+lp.replace('Y y',y+' y').replace('@',c)+' return 0; }')
C('00b850ac',sg,*P)
if __name__=='__main__': main()
