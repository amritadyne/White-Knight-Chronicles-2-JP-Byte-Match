from mx3 import *
def U(s): return s.replace('const u8*, u8, u16, const u16*, u16, u32);','const u8*, u32, u16, const u16*, u16, u32);')
CN=['for (u32 i = 0; cnt > i; i++)','for (u32 i = 0; i < cnt; i++)','u16* o2 = d; for (u32 i = 0; i < cnt; i++)']
F1=['{ int e3 = 0; u8 f1 = *p; if (f1 & 0x80) { e3 = 1; f1 &= 0x7f; } if (f1 == 0) return 2;','{ int e3 = 0; u32 f1 = *p; if (f1 & 0x80) { e3 = 1; f1 &= 0x7f; } if ((u8)f1 == 0) return 2;','{ int e3 = 0; u8 f1 = *p; if (f1 & 0x80) { e3 = 1; f1 = f1 & 0x7f; } u32 m = f1; if (m == 0) return 2;','{ int e3 = 0; u32 b1 = *p; if (b1 & 0x80) { e3 = 1; b1 &= 0x7f; } u8 f1 = b1; u32 m = f1; if (m == 0) return 2;','{ int e3 = 0; u32 b1 = *p; if (b1 & 0x80) { e3 = 1; b1 &= 0x7f; } u8 f1 = b1; if (f1 == 0) return 2;']
CK=['','u16 k = cnt; ','u16 k = 0; ']
N=[]
V=[]
for a,b in ((0,0),(1,1)):
 for c in (1,2):
  for d in range(3):
   for f in range(5):
    for k in range(3):
     s=BL[c+1].replace('for (int i = 0; i < cnt; i++)',CN[d]).replace(F1[0],F1[f])
     if d==2: s=s.replace('&d[i])','o2++)')
     if f in(2,3): s=s.replace('u32 m = f1; memcpy','memcpy').replace('int m = f1; memcpy','memcpy')
     if k: s=s.replace('x, d, cnt','x, d, k').replace('q += 2; '+CN[d][:9],'q += 2; '+CK[k]+CN[d][:9])
     if k==2: s=s.replace('q += 2; }','q += 2; k = cnt; }',1) if False else s.replace('o2++); q += 2;','o2++); q += 2; k = cnt;').replace('&d[i]); q += 2;','&d[i]); q += 2; k = cnt;')
     V.append(U(HD+A1L[a]+A2L[b]+s)); N.append((a,c,d,f,k))
if __name__=='__main__':
    r,D=bat.score('00a499a8',V,n=12)
    if min(r)==999: bat.score('00a499a8',V[:1],n=1); print(bat.comp.err)
    o=sorted(range(len(r)),key=lambda i:r[i]); print('\n'.join(str((r[i],)+N[i]) for i in o[:6])); bat.show('00a499a8',D[o[0]],3500); open(S+'/u2/last_00a499a8.cpp','w').write(V[o[0]])
