from mx3 import *
from mx4 import U
b=BL[2]; L0=re.search(r'for \(int i = 0; i < cnt; i\+\+\) \{[^}]*\}',b)[0]; print(L0)
LL=['if (cnt != 0) { u32 i = 0; do { fn_00a401d8(q, &d[i]); q += 2; i++; } while (i < cnt); }','for (u32 i = 0; i != cnt; i++) { fn_00a401d8(q, &d[i]); q += 2; }','for (u32 i = 0; i < (u32)cnt; i++) { fn_00a401d8(q, &d[i]); q += 2; }','for (u32 i = 0; !(i >= cnt); i++) { fn_00a401d8(q, &d[i]); q += 2; }','for (u32 i = 0; (int)i < (int)cnt; i++) { fn_00a401d8(q, &d[i]); q += 2; }','{ u32 i = 0; while (cnt > i) { fn_00a401d8(q, &d[i]); q += 2; i++; } }','if (cnt > 0) for (u32 i = 0; i < cnt; i++) { fn_00a401d8(q, &d[i]); q += 2; }','for (long long i = 0; i < cnt; i++) { fn_00a401d8(q, &d[i]); q += 2; }']
V=[];N=[]
for i,l in enumerate(LL):
  for xz in range(3):
   for pp in range(4):
    for a in (0,1):
     s=U(HD+A1L[a]+A2L[a]+b.replace(L0,l))
     s=s.replace('u16 x = 0;',['u16 x = 0;','u16 x;','u16 x;'][xz]).replace('u8 fl = *p++;',['u8 fl = *p++;','x = 0; u8 fl = *p++;','u8 fl = *p++; x = 0;'][xz])
     if pp==1: s=s.replace('fn_00a40130(p, &v); p++; '*7,'const u8* q = p; '+'fn_00a40130(q, &v); q++; '*7+'p = q; ')
     if pp==2: s=s.replace('fn_00a40130(p, &v); p++; '*7,'g8(p, &v); '*7).replace('\nu32 f(','\nstatic inline void g8(const u8*& p, u8* o) { fn_00a40130(p, o); p++; }\nu32 f(')
     if pp==3: s=s.replace('u8 fl = *p++;','u8 fl = *p; p++;')
     V.append(s); N.append((i,xz,pp,a))
r,D=bat.score('00a499a8',V,n=12)
if min(r)==999: bat.score('00a499a8',V[:1],n=1); print(bat.comp.err)
o=sorted(range(len(r)),key=lambda i:r[i]); print('\n'.join(str((r[i],)+N[i]) for i in o[:12])); bat.show('00a499a8',D[o[0]],3000); open(S+'/u2/last_00a499a8.cpp','w').write(V[o[0]])
