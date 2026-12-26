import nl7; from nl7 import *
l,z=F['00b850ac'][20]; sg=re.search(r'as \._Z1f(\S+)',z)[1]; z=body(z); print(sg,z[-500:])
F.clear()
i=z.index('for (int y'); j=z.index('const u8* q' if 'const u8* q' in z[i:] else 'u32 q',i) if ' q = ' in z else z.index('{',i)+1
k=z.index('} ',z.index('for (int x'))+2; core=z[j:k]
P=[]
for y in ('int','u32','long long','u64'):
  for lp in ('for (Y y = 0; ; ) { @ y++; s += 64; if (y == 4) break; d += 64; }','for (Y y = 0; y < 4; y++) { @ d += 64; s += 64; }','for (Y y = 0; y < 4; y++, s += 64, d += 64) { @ }','for (Y y = 0; y != 4; y++) { @ s += 64; d += 64; }','for (Y y = 0; y != 4; ++y, d += 64) { @ s += 64; }','for (Y y = 0; y < 4; ++y, d += 64) { @ s += 64; }','Y y = 0; do { @ y++; s += 64; d += 64; } while (y != 4);','Y y = 0; do { @ y++; s += 64; d += 64; } while (y < 4);','Y y = 0; do { @ s += 64; d += 64; } while (++y != 4);'):
    P.append(z[:i]+lp.replace('Y y',y+' y').replace('@',core)+' return 0; }')
C('00b850ac',sg,*P)
if __name__=='__main__': main()
