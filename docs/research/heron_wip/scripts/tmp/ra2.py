import sys,itertools
sys.path.insert(0,'build/heron')
from nsc import *
I='u8* q; u8* e; u32 n; q = d; e = d; n = 8;'
S='n = h.len + 8; q = (u8*)z; e = (u8*)z; }'
T='u8* y = e + 2; if (end >= y) { '
L='u32 g = (u32)end; u32 z = (u32)d + len; if (g >= z)'
Is=[I,'u8* q; u32 e; u32 n; q = d; e = (u32)d; n = 8;','u32 q; u8* e; u32 n; q = (u32)d; e = d; n = 8;','u8* q; u8* e; u32 n; e = d; n = 8; q = d;','u8* q; u8* e; u32 n; n = 8; q = d; e = d;','u8* q; u8* e; u32 n; q = d; n = 8; e = q;','u8* q; u8* e; u32 n; e = d; n = 8; q = e;','u8* q; u8* e; u32 n; q = d; n = 8;','u8* q; u8* e; u32 n; { u8* const d2 = d; e = d2; q = d2; n = 8; }','u32 n = 8; u8* q = p + 8; u8* e = p + 8;','u8* q; u8* e; u32 n; e = p + 8; q = d; n = 8;','u8* q; u8* e; u32 n; q = p + 8; e = d; n = 8;']
Ss=[S,'n = h.len + 8; e = (u8*)z; q = (u8*)z; }','q = (u8*)z; n = h.len + 8; e = (u8*)z; }','e = (u8*)z; n = h.len + 8; q = (u8*)z; }','q = (u8*)z; e = (u8*)z; n = h.len + 8; }','n = h.len + 8; q = (u8*)z; }','n = h.len + 8; q = d + h.len; e = q; }']
Ts=['u8* y = (u8*)((u32)e + 2); if (end >= y) { ',T,'u8* y = e + 2; if ((u32)end >= (u32)y) { ','u8* y = (u8*)((u32)e + 2); if ((u32)end >= (u32)y) { ','u8* y = (u8*)((u32)e + 2); if (end >= y) { ','e += 2; u8* y = e; if (end >= y) { ','u8* y = q + 2; if (end >= y) { ','e = q; u8* y = e + 2; if (end >= y) { ','if (e + 2 <= end) { u8* y = e + 2; ','u8* y = 2 + e; if (end >= y) { ']
Ls=[L,'u32 z = (u32)d + len; if ((u32)end >= z)','u32 g = (u32)end; u32 z = (u32)e + len; if (g >= z)','u8* z = q + len; if (end >= z)','u32 g = (u32)end; u32 z = (u32)p + 8 + len; if (g >= z)','u8* z = d + len; if (end >= z)']
for ad in sys.argv[1:]:
  s=open('build/heron/uk/%s.cpp'%ad).read(); b0=b=ns(s); bs=s; w=''
  if I not in s or S not in s or T not in s: print(ad,'nomatch',I in s,S in s,T in s); continue
  for a,c,d,l in itertools.product(range(len(Is)),range(len(Ss)),range(len(Ts)),range(len(Ls))):
    t=s.replace(I,Is[a]).replace(S,Ss[c]).replace(T,Ts[d]).replace(L,Ls[l])
    v=ns(t)
    if v<b: b=v;bs=t;w=(a,c,d,l)
    if v==0: break
  print(ad,b0,b,w,flush=True)
  if b<b0: open('build/heron/uk/%s.cpp'%ad,'w').write(bs)
