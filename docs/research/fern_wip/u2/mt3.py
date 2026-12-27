import mt2
from mt2 import *
P0=['u8 n = 0; u8 cc; u16 x = 0; u16 t;','u16 x = 0; u8 n = 0; u8 cc; u16 t;','u8 cc; u8 n; u16 x; u16 t; n = 0; x = 0;','u8 n; u8 cc; u16 x; u16 t; n = x = 0;','u8 n; u8 cc; u16 x; u16 t; x = n = 0;','u8 n = 0; u8 cc = 0; u16 x = 0; u16 t = 0;']
P1=['u32 key = 0xffff; u16 cnt = 0; u16 a = 0;','u16 cnt = 0; u16 a = 0; u32 key = 0xffff;','u16 cnt = 0; u32 key = 0xffff; u16 a = 0;','int key = 0xffff; int cnt = 0; int a = 0;','u32 key = 0xffff; u32 cnt = 0; u32 a = 0;','u16 key = 0xffff; u16 cnt = 0; u16 a = 0;']
mt2.DC=[p+' u8 id[127]; u16 d[1016]; '+q for p in P0 for q in P1]+[p+' '+q+' u8 id[127]; u16 d[1016];' for p in P0 for q in P1]
N=[(a,0,0,kd,md,d) for a in (0,1) for kd in ('u32',) for md in ('u32','') for d in range(len(mt2.DC))]; V=[gen(*n) for n in N]
r,D=bat.score('00a49ecc',V); o=sorted(range(len(r)),key=lambda i:r[i]); print('\n'.join(str((r[i],)+N[i]+(mt2.DC[N[i][5]],)) for i in o[:6])); bat.show('00a49ecc',D[o[0]],2000); open(S+'/u2/last_00a49ecc.cpp','w').write(V[o[0]])
