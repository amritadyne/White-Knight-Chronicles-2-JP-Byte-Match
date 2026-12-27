from rr3 import *
s=open(S+'/u2/rt2.py').read().split("V={")[0]; exec(s)
for a in ('00a2d7e4','00a2da24'):
  V=[]
  for ps,sy,sv in (('const Un& s','RK2Un','&s'),('const Un* s','PK2Un','s'),('const u8* s','PKh','s'),('u32 s','j','(const u8*)s'),('const u8 (&s)[16]','RA16_Kh','s')):
   for ck in ('u32 x = (u32)%s; if (!a || !x) return 3; ','int x = (int)%s; if (!a || !x) return 3; ','if (!a) return 3; u32 x = (u32)%s; if (!x) return 3; ','if (!a || ((u32)%s | 0) < 1u) return 3; ','bool x = %s != 0; if (!a || !x) return 3; ','u32 x = (u32)%s; u32 y = (u32)a; if (!y || !x) return 3; ','u64 x = (u32)%s; if (!a || !x) return 3; ','if (!a || nz(%s)) return 3; ','if (!a || nu((u32)%s)) return 3; ','if (nz(a) || nz(%s)) return 3; '):
    c0=ck%(('s' if ps=='u32 s' else sv))
    for h in range(4):
     arg=['s_','(const void*)(u32)s_','q','(const void*)((u32)s_ + 0)'][h]; q='const void* q = s_; ' if h==2 else ''
     h16='static inline void h16(u8* d, const void* s_) { __builtin_memcpy(d, s_, 16); }\n'
     if a=='00a2d7e4': h8='static inline void h8(u8* d, const void* s_) { u64 v; %sfn_00a3cfac(&v, %s); __builtin_memcpy(d, &v, 8); }\n'%(q,arg)
     else: h8='static inline void h8(u8* d, const void* s_) { u64 v; %s__builtin_memcpy(&v, %s, 8); fn_00a3cf08(d, v); }\n'%(q,arg)
     for tv in ('u64 v;','Vv v;','u8 v[8];'):
      if a=='00a2da24' and tv!='u64 v;': continue
      hh=h8.replace('u64 v;',tv).replace('&v','v' if '[' in tv else '&v')
      for ret in (0,1):
       if ret: hh2=hh.replace('void h8(u8* d, const void* s_)','u64 h8(const void* s_)').replace('__builtin_memcpy(d, &v, 8);','return v;')
       else: hh2=hh
       if ret and (a!='00a2d7e4' or tv!='u64 v;'): continue
       k8='h8(a->d, %s);'%sv if not ret else '{ u64 w = h8(%s); __builtin_memcpy(a->d, &w, 8); }'%sv
       k16='h16(a->d, %s);'%sv
       b=sw(k16,k8,k8+' a->v = p | q << 16;') if a=='00a2d7e4' else sw(k8,k16,k16+' a->v = p | q << 16;')
       V.append(H.replace('struct B4','struct Vv { u32 a, b; }; struct B4')+'static inline bool nz(const void* p) { return p == 0; }\nstatic inline bool nu(u32 p) { return p == 0; }\n'+h16+hh2+'u32 f(Ad* a, u32 t, %s, u16 p, u32 q) { %s }\n// as ._Z1fP2Adj%stj %s\n'%(ps,c0+I+b,sy,a))
  r,D=bat.score(a,V,fl=['-O2']); import collections; m=sorted(range(len(V)),key=lambda i:r[i]); print(a,collections.Counter(r).most_common(8)); bat.show(a,D[m[0]],500)
  open(S+'/u2/last_%s.cpp'%a,'w').write(V[m[0]])
  if r[m[0]]==0: open(S+'/gm/u2_%s.cpp'%a,'w').write(V[m[0]]); print('MATCH',V[m[0]][-900:])
